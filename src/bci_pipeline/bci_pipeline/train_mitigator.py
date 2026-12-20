"""Train the LEARNED jitter mitigator on logs from the simulated arm.

  ros2 run bci_pipeline train_mitigator                 # subject 1, runs/sim train sessions

Input: training sessions written by sim_logger (Gazebo) or sim_twin, split
"train", condition "raw": PhysioNet training runs replayed through a decoder
that never saw them (fold_decoders), logged together with the arm's
/joint_states. NO synthetic jitter: the jitter the model learns to undo is
the real decoder's (wrong classes, flicker, false activations during T0 rest).
Sessions whose manifest records injected jitter are refused.

Steps
  1. System identification: fit the arm's velocity response (pure delay +
     first-order lag) from the logged controller commands -> /joint_states
     velocity. Used to score candidates in ARM space (what the joints do),
     not just command space.
  2. Features: replay each session message by message through
     mitigator_core.FeatureStream (the node's own code). Target: the cue the
     subject was given (/bci/true_label).
  3. Model: standardise + multinomial logistic regression. Regularisation C
     picked by leave-one-PhysioNet-run-out CV (all seeds of a run held out
     together). Three feature sets are trained: decoder probs + mapper
     command history (main), probs only, command only (ablations).
  4. Output stage, tuned on the out-of-fold class probabilities through the
     identified arm: soft/hard output, threshold, low-pass cutoff (fraction
     of the decision Nyquist). Cost and constraint are the same as
     train_reducer, so the two are comparable:
        cost = NRMSE + w_jerk*log10(jerk ratio) + w_flicker*log10(reversal ratio)
        subject to correct-direction time >= min_correct x the raw decoder's
               AND movement during cues >= min_move x the raw decoder's
        (the movement limit stops it from winning by keeping the arm still)
  5. Fit on all training sessions, write models/jitter_mitigator_S###.json
     (+ _probsonly / _cmdonly), log the job to runs/train_log.jsonl.
Test runs are never read here.
"""
import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, log_loss
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from bci_pipeline.eeg_common import CLASSES, DEFAULT_MODEL_DIR
from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, DRIVEN, MIN_CORRECT, MIN_MOVE,
                                      evaluate, feasible, limits_str, objective_cost,
                                      provenance, tuning_limits)
from bci_pipeline.mitigator_core import (FEATURE_DEFAULTS, OUTPUT_DEFAULTS, FeatureStream,
                                         LinearSoftmax, OutputStage, arm_response,
                                         fit_arm_response, replay_features)
from bci_pipeline.simlog import (DEFAULT_RUNS_DIR, aligned, append_jsonl, find_sessions,
                                 git_commit, has_synthetic_jitter, load_session,
                                 message_sequence, zoh)

VARIANTS = {'': dict(use_probs=True, use_cmd=True),
            '_probsonly': dict(use_probs=True, use_cmd=False),
            '_cmdonly': dict(use_probs=False, use_cmd=True)}
C_GRID = [0.001, 0.01, 0.1, 1.0]
WEIGHT_GRID = [None, 'balanced']
OUTPUT_GRID = [dict(mode='soft', threshold=0.0)] + \
              [dict(mode='hard', threshold=t) for t in (0.0, 0.3, 0.4, 0.5, 0.6)]
CUTOFF_GRID = [0.15, 0.25, 0.35, 0.5, 0.75, 1.0]


def load_training(sim_dir, subject):
    paths = find_sessions(sim_dir, split='train', condition='raw', subject=subject)
    if not paths:
        raise SystemExit(f'no real-data training sessions in {sim_dir} (split=train, condition=raw, '
                         'pipeline v3). Collect them: ./scripts/collect_sim_data.sh train')
    sessions = [load_session(p) for p in paths]
    bad = [m['session_id'] for m, _ in sessions if has_synthetic_jitter(m)]
    if bad:                                     # belt and braces: find_sessions already skips them
        raise SystemExit(f'refusing to train on sessions with synthetic jitter: {bad}')
    sources = {m.get('source') for m, _ in sessions}
    if len(sources) > 1:
        raise SystemExit(f'training sessions mix sources {sources}; keep gazebo and twin apart '
                         '(move one set out of runs/sim or pass --source)')
    return sessions, sources.pop()


def identify_arm(sessions, fs):
    c, v = [], []
    for _, s in sessions:
        if len(s.get('js_t', [])) < 10:
            continue
        a = aligned(s, fs)
        for j in DRIVEN:
            c.append(a['cmd_ctrl'][:, j])
            v.append(a['js_vel'][:, j])
    if not c:
        return dict(delay_s=0.0, tau_s=0.0, r2=float('nan'), note='no /joint_states logged')
    return fit_arm_response(np.concatenate(c), np.concatenate(v), fs)


def build(sessions, feat, cmd_hz):
    """Per session: features X, labels y, plus streams needed for scoring."""
    out = []
    for m, s in sessions:
        cmd, new, t = message_sequence(s)
        X = replay_features(cmd, new, cmd_hz=cmd_hz, **feat)
        y = zoh(s['true_label_t'], s['true_label'], t, 4).astype(int)
        clean = zoh(s['cmd_clean_t'], s['cmd_clean'], t, 0.0)
        out.append(dict(m=m, X=X, y=y, cmd=cmd, clean=clean, group=int(m['run'])))
    return out


def fit_lr(X, y, C, class_weight=None):
    return Pipeline([('scale', StandardScaler()),
                     ('lr', LogisticRegression(C=C, class_weight=class_weight,
                                               max_iter=2000))]).fit(X, y)


def proba_full(pipe, X):
    p = pipe.predict_proba(X)
    full = np.zeros((len(X), len(CLASSES)))
    full[:, pipe.named_steps['lr'].classes_] = p
    return full


def oof(data, C, cw=None):
    groups = sorted({d['group'] for d in data})
    P = [None] * len(data)
    for g in groups:
        tr = [d for d in data if d['group'] != g]
        pipe = fit_lr(np.concatenate([d['X'] for d in tr]), np.concatenate([d['y'] for d in tr]),
                      C, cw)
        for i, d in enumerate(data):
            if d['group'] == g:
                P[i] = proba_full(pipe, d['X'])
    return P


def score_output(data, P, out_p, arm, args, refs):
    ms = []
    for d, p in zip(data, P):
        V = OutputStage(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz,
                        **dict(out_p, speed=args.speed)).process_block(p)
        ms.append(evaluate(arm_response(V, arm, args.cmd_hz), d['y'], args.cmd_hz, args.speed))
    agg = {k: float(np.nanmean([m[k] for m in ms])) for k in ms[0]}
    agg['cost'] = objective_cost(agg, refs, ms, args.w_jerk, args.w_flicker)
    return agg


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--runs-dir', default=str(DEFAULT_RUNS_DIR))
    ap.add_argument('--model-dir', default=str(DEFAULT_MODEL_DIR))
    ap.add_argument('--decision-hz', type=float, default=DECISION_HZ)
    ap.add_argument('--cmd-hz', type=float, default=CMD_HZ)
    ap.add_argument('--speed', type=float, default=0.3)
    ap.add_argument('--w-jerk', type=float, default=0.15)
    ap.add_argument('--w-flicker', type=float, default=0.15)
    ap.add_argument('--min-correct', type=float, default=MIN_CORRECT)
    ap.add_argument('--min-move', type=float, default=MIN_MOVE,
                    help='keep >= this x the raw decoder\'s movement during cues')
    args = ap.parse_args()
    t0 = time.time()
    np.seterr(over='ignore', divide='ignore', invalid='ignore')   # LDLJ of near-flat segments
    s3 = f'S{args.subject:03d}'
    sim_dir = Path(args.runs_dir) / 'sim'
    sessions, source = load_training(sim_dir, args.subject)
    runs = sorted({int(m['run']) for m, _ in sessions})
    seeds = sorted({int(m['seed']) for m, _ in sessions})
    print(f'{s3}: {len(sessions)} training sessions from {source.upper()} '
          f'(runs {runs}, seeds {seeds})')
    if source == 'twin':
        print('  NOTE: twin sessions = offline stand-in, not Gazebo. Fine for testing the code.')

    # 1. arm response ------------------------------------------------------
    arm = identify_arm(sessions, args.cmd_hz)
    print(f'\n[1] arm velocity response (from /joint_states): delay {arm["delay_s"] * 1000:.0f} ms, '
          f'first-order tau {arm["tau_s"] * 1000:.0f} ms, R2 {arm["r2"]:.3f}')

    # 2-3. features + model per variant -----------------------------------
    print('\n[2] features + leave-one-run-out CV of the classifier')
    fitted, cv_report, oof_main, data_main = {}, {}, None, None
    for suffix, flags in VARIANTS.items():
        feat = dict(FEATURE_DEFAULTS, **flags, speed=args.speed)
        data = build(sessions, feat, args.cmd_hz)
        y_all = np.concatenate([d['y'] for d in data])
        best = None
        for C, cw in itertools.product(C_GRID, WEIGHT_GRID):
            P = oof(data, C, cw)
            Pa = np.concatenate(P)
            ll = log_loss(y_all, np.clip(Pa, 1e-9, 1), labels=list(range(len(CLASSES))))
            bacc = balanced_accuracy_score(y_all, np.argmax(Pa, 1))
            if best is None or bacc > best[3]:         # selected on OOF balanced accuracy
                best = (C, cw, ll, bacc, P)
        C, cw, ll, bacc, P = best
        name = 'probs + command' if suffix == '' else suffix[1:]
        n_feat = data[0]['X'].shape[1]
        print(f'  {name:<16} {n_feat:>3} features  C={C:<6g} class_weight={cw}  OOF balanced acc '
              f'{bacc:.3f}  log-loss {ll:.3f}')
        pipe = fit_lr(np.concatenate([d['X'] for d in data]), y_all, C, cw)
        fitted[suffix] = (feat, pipe, dict(C=C, class_weight=cw, oof_log_loss=ll,
                                           oof_balanced_acc=bacc, n_features=n_feat,
                                           n_samples=int(len(y_all))))
        cv_report[name] = fitted[suffix][2]
        if suffix == '':
            oof_main, data_main = P, data
    # decoder alone, same samples, for reference
    raw_bacc = balanced_accuracy_score(
        np.concatenate([d['y'] for d in data_main]),
        np.concatenate([np.argmax(replay_features(d['cmd'], message_sequence(s)[1],
                                                  cmd_hz=args.cmd_hz, use_probs=True,
                                                  use_cmd=False)[:, :5], 1)
                        for d, (_, s) in zip(data_main, sessions)]))
    print(f'  (decoder argmax alone on the same samples: balanced acc {raw_bacc:.3f})')

    # 4. output stage -------------------------------------------------------
    print('\n[3] output stage, tuned on out-of-fold probabilities through the identified arm')
    refs = [evaluate(arm_response(d['cmd'], arm, args.cmd_hz), d['y'], args.cmd_hz, args.speed)
            for d in data_main]
    clean = [evaluate(arm_response(d['clean'], arm, args.cmd_hz), d['y'], args.cmd_hz, args.speed)
             for d in data_main]
    raw = {k: float(np.nanmean([m[k] for m in clean])) for k in ('correct_pct', 'cue_moving_pct')}
    limits = tuning_limits(raw, args.min_correct, args.min_move)
    print(f'  raw decoder (no mitigation): NRMSE {np.mean([r["tracking_nrmse"] for r in refs]):.3f}, '
          f'jerk {np.mean([r["rms_jerk"] for r in refs]):.0f}; constraint {limits_str(limits)}')
    best, n_ok = None, 0
    for o, cf in itertools.product(OUTPUT_GRID, CUTOFF_GRID):
        out_p = dict(OUTPUT_DEFAULTS, **o, cutoff_frac=cf)
        m = score_output(data_main, oof_main, out_p, arm, args, refs)
        if not feasible(m, limits):
            continue
        n_ok += 1
        if best is None or m['cost'] < best[1]['cost']:
            best = (out_p, m)
    if best is None:
        out_p = dict(OUTPUT_DEFAULTS, mode='hard', threshold=0.0, cutoff_frac=1.0)
        val = score_output(data_main, oof_main, out_p, arm, args, refs)
        print(f'  WARNING: nothing met {limits_str(limits)}; using hard output, widest cutoff')
    else:
        out_p, val = best
    stage = OutputStage(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz, **dict(out_p, speed=args.speed))
    print(f'  chosen: {stage.describe()}  ({n_ok} settings feasible)')
    print(f'  validation (OOF, arm space): NRMSE {val["tracking_nrmse"]:.3f}  jerk '
          f'{val["rms_jerk"]:.0f}  correct {val["correct_pct"]:.1f}%  moving '
          f'{val["cue_moving_pct"]:.1f}%  precision {val["dir_precision"]:.2f}  false starts/min '
          f'{val["false_starts_per_min"]:.1f}  reversals/min {val["reversals_per_min"]:.1f}')

    # 5. save ----------------------------------------------------------------
    model_dir = Path(args.model_dir)
    model_dir.mkdir(parents=True, exist_ok=True)
    common = dict(
        **provenance(),
        subject=args.subject, classes=CLASSES, source=source,
        trained_on=dict(sessions=[m['session_id'] for m, _ in sessions], runs=runs, seeds=seeds,
                        decoders=sorted({Path(m['decoder_model']).name for m, _ in sessions}),
                        target='/bci/true_label (the cue given to the subject)'),
        rates=dict(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz),
        arm=arm, output=dict(out_p, speed=args.speed, cutoff_hz=stage.cutoff_hz, wn=stage.wn),
        objective=dict(w_jerk=args.w_jerk, w_flicker=args.w_flicker,
                       min_correct=args.min_correct, min_move=args.min_move,
                       validation_metrics=val),
        cv=cv_report, git_commit=git_commit(model_dir.resolve().parent),
        created=time.strftime('%Y-%m-%dT%H:%M:%S'))
    written = []
    for suffix, (feat, pipe, cv) in fitted.items():
        params = dict(common, variant=suffix[1:] or 'probs+command', features=feat,
                      feature_names=FeatureStream(cmd_hz=args.cmd_hz, **feat).names(),
                      model=LinearSoftmax.from_sklearn(pipe).to_dict())
        p = model_dir / f'jitter_mitigator_{s3}{suffix}.json'
        p.write_text(json.dumps(params, indent=1))
        written.append(str(p))
    print(f'\nsaved -> {", ".join(Path(w).name for w in written)}')
    append_jsonl(Path(args.runs_dir) / 'train_log.jsonl', dict(
        job='train_mitigator', created=common['created'], subject=args.subject, source=source,
        n_sessions=len(sessions), runs=runs, seeds=seeds, arm=arm, cv=cv_report,
        decoder_alone_balanced_acc=raw_bacc, output=common['output'], validation=val,
        written=written, git_commit=common['git_commit'], seconds=round(time.time() - t0, 1)))
    print(f'logged -> {Path(args.runs_dir) / "train_log.jsonl"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
