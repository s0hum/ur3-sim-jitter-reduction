"""Fair comparison + trial-level statistics on the logged Gazebo sessions.

  ros2 run bci_pipeline compare_stages          # subject 1, runs/sim (Gazebo sessions)

Two questions evaluate_sim leaves open:

  1. FAIR BASELINE. The Phase 5 Butterworth reducer was tuned offline on
     commanded velocity (no soft limits, no sim). The learned mitigator was
     tuned on the Gazebo training logs. Here the Butterworth command stage is
     RE-TUNED on the same Gazebo training logs, with the same cost, the same
     constraint and the same arm model as train_mitigator, then both are
     replayed on the identical logged real decoder output of the test runs.
     The command-only learned model is the like-for-like rival (it also sees
     only the mapper commands); the probs variants are reported separately
     because they also read the decoder probabilities (they partly re-decode).

  2. UNCERTAINTY. There is no synthetic jitter (pipeline v3), so the replay
     is deterministic and the unit of replication is the cue trial. Each test
     run is cut into trials (cue onset -> next cue onset), metrics are
     averaged over repeats per trial, and paired differences
     (B - A) get a 95 % bootstrap CI over trials. Still one subject: these CIs
     say how stable the result is across this subject's trials, nothing about
     other people.

Writes results/sim_stats_S###.{md,json} and appends runs/eval_log.jsonl.
"""
import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np

from bci_pipeline.eeg_common import DEFAULT_MODEL_DIR
from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, DRIVEN, JitterReducer, _dir_of,
                                      MIN_CORRECT, MIN_MOVE, class_to_velocity, evaluate,
                                      feasible, limits_str, objective_cost,
                                      require_real_data_params, segments, tuning_limits)
from bci_pipeline.mitigator_core import Mitigator, arm_response, fit_arm_response
from bci_pipeline.simlog import (DEFAULT_RUNS_DIR, aligned, append_jsonl, find_sessions,
                                 git_commit, load_session, message_sequence, zoh)

SEARCH_RED = dict(gate_s=[0.0, 0.1, 0.2, 0.3, 0.4],
                  cutoff_frac=[0.15, 0.25, 0.35, 0.5, 0.75, 1.0])
TRIAL_METRICS = [('nrmse', 'tracking NRMSE', -1), ('correct_pct', 'correct direction %', +1),
                 ('dir_precision', 'direction precision', +1), ('cue_moving_pct', 'moving during cue %', +1),
                 ('wrong_pct', 'wrong direction %', -1), ('latency_s', 'latency s', -1),
                 ('false_starts', 'false starts / trial', -1), ('rms_jerk', 'RMS jerk', -1)]


def replay(stage, cmd, new, fs, decision_hz):
    if stage is None:
        return cmd
    kind, p = stage
    if kind == 'reducer':
        return JitterReducer(cmd_hz=fs, decision_hz=decision_hz, **p).process_block(cmd)
    require_real_data_params(json.loads(Path(p).read_text()), p)
    mit = Mitigator.load(p)
    return np.stack([mit.step(c, q)[0] for c, q in zip(cmd, new)])


def prep(sessions):
    out = []
    for m, s in sessions:
        cmd, new, t = message_sequence(s)
        y = zoh(s['true_label_t'], s['true_label'], t, 4).astype(int)
        clean = zoh(s['cmd_clean_t'], s['cmd_clean'], t, 0.0)
        sel = (t >= s['probs_t'][0]) & (t <= s['probs_t'][-1] + 1.0)
        out.append(dict(m=m, cmd=cmd, new=new, y=y, clean=clean, sel=sel))
    return out


def score(data, stage, arm, args, refs=None):
    ms = []
    for d in data:
        V = replay(stage, d['cmd'], d['new'], args.cmd_hz, args.decision_hz)
        ms.append(evaluate(arm_response(V, arm, args.cmd_hz)[d['sel']], d['y'][d['sel']],
                           args.cmd_hz, args.speed))
    agg = {k: float(np.nanmean([m[k] for m in ms])) for k in ms[0]}
    if refs is not None:
        agg['cost'] = objective_cost(agg, refs, ms, args.w_jerk, args.w_flicker)
    return agg


def retune_reducer(train, arm, args):
    refs = [evaluate(arm_response(d['cmd'], arm, args.cmd_hz)[d['sel']], d['y'][d['sel']],
                     args.cmd_hz, args.speed) for d in train]
    clean = [evaluate(arm_response(d['clean'], arm, args.cmd_hz)[d['sel']], d['y'][d['sel']],
                      args.cmd_hz, args.speed) for d in train]
    raw = {k: float(np.nanmean([c[k] for c in clean])) for k in ('correct_pct', 'cue_moving_pct')}
    limits = tuning_limits(raw, args.min_correct, args.min_move)
    best, n_ok = None, 0
    for g, cf in itertools.product(SEARCH_RED['gate_s'], SEARCH_RED['cutoff_frac']):
        p = dict(gate_s=g, cutoff_frac=cf, order=2, deadband=0.5, speed=args.speed)
        m = score(train, ('reducer', p), arm, args, refs)
        if not feasible(m, limits):
            continue
        n_ok += 1
        if best is None or m['cost'] < best[1]['cost']:
            best = (p, m)
    if best is None:                    # nothing feasible: lightest filter, say so in the report
        p = dict(gate_s=0.0, cutoff_frac=1.0, order=2, deadband=0.5, speed=args.speed)
        best = (p, score(train, ('reducer', p), arm, args, refs))
    return best, n_ok, limits


# ------------------------------------------------------------ trial stats
def trials(truth):
    """(start, end) of each trial: a cue onset to the next cue onset (cue + rest)."""
    cue = segments(truth != 4)
    starts = [a for a, _ in cue]
    return [(a, b) for a, b in zip(starts, starts[1:] + [len(truth)])]


def trial_metrics(V, truth, fs, speed):
    ideal = np.stack([class_to_velocity(int(c), 5, speed) for c in truth])
    out_d, want_d = _dir_of(V, speed), _dir_of(ideal, speed)
    rows = []
    for a, b in trials(truth):
        cue_end = a + int(np.sum(truth[a:b] != 4))
        c = slice(a, cue_end)
        hit = np.flatnonzero(out_d[c] == want_d[a])
        moving = out_d[a:b] != 0
        onsets = np.flatnonzero(np.diff(moving.astype(int)) == 1) + 1 + a
        jerk = np.diff(V[a:b][:, list(DRIVEN)], 2, axis=0) * fs ** 2
        rows.append(dict(
            nrmse=float(np.sqrt(np.mean(np.sum((V[a:b] - ideal[a:b]) ** 2, 1))) / speed),
            correct_pct=float(100 * np.mean(out_d[c] == want_d[c])),
            wrong_pct=float(100 * np.mean((out_d[c] != want_d[c]) & (out_d[c] != 0))),
            cue_moving_pct=float(100 * np.mean(out_d[c] != 0)),
            dir_precision=float(np.mean(out_d[c][out_d[c] != 0] == want_d[c][out_d[c] != 0]))
            if (out_d[c] != 0).any() else np.nan,
            latency_s=float(hit[0] / fs) if len(hit) else np.nan,
            false_starts=float(np.sum(truth[onsets] == 4)),
            rms_jerk=float(np.sqrt(np.mean(np.sum(jerk ** 2, 1)))) if len(jerk) else np.nan))
    return rows


def closed_loop_trials(sessions, fs, speed):
    """{condition: {(run, trial): {metric: mean over seeds}}} from measured joint velocity."""
    acc = {}
    for m, s in sessions:
        a = aligned(s, fs)
        t0, t1 = s['probs_t'][0], s['probs_t'][-1] + 1.0
        sel = (a['t'] >= t0) & (a['t'] <= t1)
        rows = trial_metrics(a['js_vel'][sel], a['truth'][sel], fs, speed)
        for k, r in enumerate(rows):
            acc.setdefault(m['condition'], {}).setdefault((int(m['run']), k), []).append(r)
    return {c: {key: {mk: float(np.nanmean([r[mk] for r in rs])) for mk in rs[0]}
                for key, rs in d.items()} for c, d in acc.items()}


def paired_ci(A, B, metric, n_boot=10000, seed=0):
    keys = sorted(set(A) & set(B))
    d = np.array([B[k][metric] - A[k][metric] for k in keys])
    d = d[~np.isnan(d)]
    if len(d) < 3:
        return dict(n=len(d), mean=np.nan, lo=np.nan, hi=np.nan)
    rng = np.random.default_rng(seed)
    boots = rng.choice(d, (n_boot, len(d)), replace=True).mean(1)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return dict(n=int(len(d)), mean=float(d.mean()), lo=float(lo), hi=float(hi))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--runs-dir', default=str(DEFAULT_RUNS_DIR))
    ap.add_argument('--model-dir', default=str(DEFAULT_MODEL_DIR))
    ap.add_argument('--results-dir', default=None)
    ap.add_argument('--source', default='gazebo')
    ap.add_argument('--speed', type=float, default=0.3)
    ap.add_argument('--cmd-hz', type=float, default=CMD_HZ)
    ap.add_argument('--decision-hz', type=float, default=DECISION_HZ)
    ap.add_argument('--w-jerk', type=float, default=0.15)
    ap.add_argument('--w-flicker', type=float, default=0.15)
    ap.add_argument('--min-correct', type=float, default=MIN_CORRECT)
    ap.add_argument('--min-move', type=float, default=MIN_MOVE)
    args = ap.parse_args()
    import warnings
    warnings.filterwarnings('ignore', category=RuntimeWarning)
    np.seterr(all='ignore')
    t0 = time.time()
    s3 = f'S{args.subject:03d}'
    sim = Path(args.runs_dir) / 'sim'
    md_dir = Path(args.model_dir)
    res_dir = Path(args.results_dir or md_dir.resolve().parent / 'results')
    res_dir.mkdir(parents=True, exist_ok=True)
    load = lambda **k: [load_session(p) for p in find_sessions(sim, subject=args.subject,
                                                               source=args.source, **k)]
    train = load(split='train', condition='raw')
    test_all = load(split='test')
    test_jit = [x for x in test_all if x[0]['condition'] == 'raw']
    if not train or not test_jit:
        raise SystemExit(f'need {args.source} train (raw) and test (raw) sessions in {sim}')
    print(f'{s3}: {len(train)} train + {len(test_all)} test sessions ({args.source})')

    # arm model from the training logs (same as train_mitigator)
    c, v = [], []
    for _, s in train:
        a = aligned(s, args.cmd_hz)
        for j in DRIVEN:
            c.append(a['cmd_ctrl'][:, j]); v.append(a['js_vel'][:, j])
    arm = fit_arm_response(np.concatenate(c), np.concatenate(v), args.cmd_hz)
    print(f'arm (train logs): delay {arm["delay_s"] * 1000:.0f} ms, tau {arm["tau_s"] * 1000:.0f} ms, '
          f'R2 {arm["r2"]:.3f}')

    # 1. fair baseline --------------------------------------------------------
    tr, te = prep(train), prep(test_jit)
    (red_p, red_val), n_ok, min_c = retune_reducer(tr, arm, args)
    print(f'\n[1] Butterworth re-tuned on the same {args.source} training logs: gate {red_p["gate_s"]:g} s, cutoff '
          f'{red_p["cutoff_frac"]:g} x decision Nyquist  ({n_ok} feasible, {limits_str(min_c)})')
    phase5 = json.loads((md_dir / f'jitter_reducer_{s3}.json').read_text())
    require_real_data_params(phase5, md_dir / f'jitter_reducer_{s3}.json')
    phase5 = phase5['reducer']
    phase5 = {k: phase5[k] for k in ('gate_s', 'cutoff_frac', 'order', 'deadband', 'speed')}
    stages = {
        'raw decoder output (no mitigation)': None,
        'Butterworth, Phase 5 params': ('reducer', phase5),
        'Butterworth, re-tuned on the same sim logs': ('reducer', red_p),
        'learned, command history only': ('learned', md_dir / f'jitter_mitigator_{s3}_cmdonly.json'),
        'learned, decoder probs only': ('learned', md_dir / f'jitter_mitigator_{s3}_probsonly.json'),
        'learned, probs + command (deployed)': ('learned', md_dir / f'jitter_mitigator_{s3}.json'),
    }
    fair = {}
    for name, st in stages.items():
        per_seed = {}
        for d in te:
            V = replay(st, d['cmd'], d['new'], args.cmd_hz, args.decision_hz)
            m = evaluate(arm_response(V, arm, args.cmd_hz)[d['sel']], d['y'][d['sel']],
                         args.cmd_hz, args.speed)
            per_seed.setdefault(int(d['m']['seed']), []).append(m)
        means = [{k: np.nanmean([m[k] for m in ms]) for k in ms[0]} for ms in per_seed.values()]
        fair[name] = {k: float(np.nanmean([m[k] for m in means])) for k in means[0]}
        r = fair[name]
        print(f'  {name:<38} NRMSE {r["tracking_nrmse"]:.3f}  jerk {r["rms_jerk"]:7.1f}  correct '
              f'{r["correct_pct"]:5.1f}%  wrong {r["wrong_pct"]:5.1f}%  FS/min '
              f'{r["false_starts_per_min"]:5.1f}  latency {r["latency_s"]:.2f}')

    # 2. trial-level paired CIs, closed loop (measured) -------------------------
    trial = closed_loop_trials(test_all, args.cmd_hz, args.speed)
    pairs = [('reduced', 'learned'), ('raw', 'learned'), ('raw', 'reduced')]
    stats = {}
    print('\n[2] closed loop, measured joint velocity: paired difference (B - A), 95% bootstrap CI over trials')
    for a_, b_ in pairs:
        if a_ not in trial or b_ not in trial:
            continue
        stats[f'{b_} - {a_}'] = {}
        for mk, label, better in TRIAL_METRICS:
            ci = paired_ci(trial[a_], trial[b_], mk)
            ci['better_sign'] = better
            ci['clear'] = bool(ci['n'] >= 3 and (ci['lo'] > 0 or ci['hi'] < 0))
            stats[f'{b_} - {a_}'][mk] = ci
            print(f'  {b_:>8} - {a_:<8} {label:<22} {ci["mean"]:+8.3f}  [{ci["lo"]:+8.3f}, '
                  f'{ci["hi"]:+8.3f}]  n={ci["n"]}' + ('  *' if ci['clear'] else ''))

    # report ---------------------------------------------------------------------
    cols = [('tracking_nrmse', 'NRMSE ↓', '{:.3f}'), ('rms_jerk', 'RMS jerk ↓', '{:.1f}'),
            ('sparc', 'SPARC ↑', '{:.2f}'), ('correct_pct', 'correct dir % ↑', '{:.1f}'),
            ('dir_precision', 'dir precision ↑', '{:.2f}'), ('cue_moving_pct', 'moving in cues % ↑', '{:.1f}'),
            ('wrong_pct', 'wrong dir % ↓', '{:.1f}'), ('false_starts_per_min', 'false starts/min ↓', '{:.1f}'),
            ('reversals_per_min', 'reversals/min ↓', '{:.1f}'), ('latency_s', 'latency s ↓', '{:.2f}')]
    n_trials = len(next(iter(trial.values())))
    L = [f'# Fair comparison and trial-level statistics - {s3} ({args.source})', '',
         f'{len(train)} training and {len(test_all)} test sessions ({args.source}). '
         f'Arm response fitted on the training logs: delay {arm["delay_s"] * 1000:.0f} ms, '
         f'tau {arm["tau_s"] * 1000:.0f} ms (R² {arm["r2"]:.3f}).', '',
         '## 1. Same data, same cost: every stage replayed on the logged real decoder output', '',
         f'The Butterworth command stage was re-tuned on the same {args.source} training logs the learned '
         f'models were trained on (same cost and constraint as `train_mitigator`): gate '
         f'{red_p["gate_s"]:g} s, cutoff {red_p["cutoff_frac"]:g} × decision Nyquist. '
         'Command-only stages see exactly the same input; the probs variants also read the decoder '
         'output, so they are a decision-stage method, not a pure jitter filter.', '',
         '| stage | ' + ' | '.join(c[1] for c in cols) + ' |', '|---' * (len(cols) + 1) + '|']
    for name, r in fair.items():
        L.append(f'| {name} | ' + ' | '.join(f.format(r[k]) for k, _, f in cols) + ' |')
    L += ['', f'## 2. Closed loop (measured joint velocity): paired differences over {n_trials} cue trials', '',
          'Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats '
          'first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired '
          'difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 '
          'in the worse direction. Latency only exists for trials where BOTH conditions reached the '
          'cued direction, so its n is smaller (see the json).', '',
          '| comparison | metric | mean difference | 95 % CI | |', '|---|---|---|---|---|']
    for comp, d in stats.items():
        for mk, label, better in TRIAL_METRICS:
            ci = d[mk]
            mark = '' if not ci['clear'] else ('✓' if np.sign(ci['mean']) == better else '✗')
            L.append(f'| {comp} | {label} | {ci["mean"]:+.3f} | [{ci["lo"]:+.3f}, {ci["hi"]:+.3f}] | {mark} |')
    L += ['', f'One subject ({s3}), two held-out runs, simulation only.']
    md = res_dir / f'sim_stats_{s3}.md'
    md.write_text('\n'.join(L) + '\n')
    js = dict(subject=args.subject, source=args.source, arm=arm, retuned_reducer=red_p,
              retuned_validation=red_val, fair_offline=fair, trial_stats=stats,
              n_trials=n_trials, created=time.strftime('%Y-%m-%dT%H:%M:%S'),
              git_commit=git_commit(md_dir.resolve().parent))
    (res_dir / f'sim_stats_{s3}.json').write_text(json.dumps(js, indent=1))
    append_jsonl(Path(args.runs_dir) / 'eval_log.jsonl', dict(job='compare_stages', **js,
                 report=str(md), seconds=round(time.time() - t0, 1)))
    print(f'\nreport -> {md}')


if __name__ == '__main__':
    main()
