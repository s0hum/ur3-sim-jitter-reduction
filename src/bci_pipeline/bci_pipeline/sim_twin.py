"""Offline stand-in for the Gazebo session: same chain, same log format.

NOT a replacement for the simulator. It exists so the collection -> training
-> evaluation code can be tested end to end without Gazebo, and so you can
dry-run a plan before spending an hour of sim time. Sessions it writes are
marked source = "twin" and every report says so; train_mitigator and
evaluate_sim refuse to mix twin and gazebo sessions.

Chain (one 50 Hz loop, the same core code the nodes run):
  PhysioNet run -> CSP+LDA (fold decoder for train runs) -> [DecisionFilter]
  -> mapper (soft limits on the integrated arm position)
  -> [JitterReducer | learned Mitigator] -> arm (delay + first-order lag)
No synthetic jitter is injected: the only jitter is the real decoder's.

  ros2 run bci_pipeline sim_twin --split train
  ros2 run bci_pipeline sim_twin --split test --conditions raw reduced learned
  ros2 run bci_pipeline sim_twin --split test --conditions decision command   # RQ2 ablation
"""
import argparse
import json
import time
from pathlib import Path

import joblib
import numpy as np

from bci_pipeline.eeg_common import DEFAULT_DATA_DIR, DEFAULT_MODEL_DIR
from bci_pipeline.fold_decoders import decode_run
from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, JITTER_SOURCE, LIFT, PAN,
                                      DecisionFilter, JitterReducer, SoftLimiter,
                                      class_to_velocity, require_real_data_params)
from bci_pipeline.mitigator_core import Mitigator
from bci_pipeline.simlog import (DEFAULT_RUNS_DIR, PIPELINE_VERSION, git_commit, save_session,
                                 session_id)

TWIN_ARM = dict(delay_s=0.02, tau_s=0.05, vel_noise=0.0)
PAN_LIM, LIFT_LIM = (-3.0, 3.0), (-2.4, -0.8)
HOME = dict(pan=0.0, lift=-1.57)


def run_session(run, seed, condition, split, args, repo):
    subject = args.subject
    t_dec, probs, truth_dec, model_desc = decode_run(run, subject, args.data_dir, args.model_dir,
                                                     args.decision_hz, use_folds=(split == 'train'))
    t_end = t_dec[-1]
    reducer_params = json.loads(Path(args.reducer).read_text()) if Path(args.reducer).exists() else {}
    # reduced = decision filter + command reducer; decision / command = one stage only (RQ2 ablation)
    if condition in ('reduced', 'decision', 'command'):
        require_real_data_params(reducer_params, args.reducer)
    dfilt = DecisionFilter(**reducer_params['decision_filter']) \
        if condition in ('reduced', 'decision') else None
    red = JitterReducer(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz,
                        **{k: v for k, v in reducer_params['reducer'].items()
                           if k in ('gate_s', 'cutoff_frac', 'order', 'deadband', 'speed')}) \
        if condition in ('reduced', 'command') else None
    mit = None
    if condition == 'learned':
        require_real_data_params(json.loads(Path(args.mitigator).read_text()), args.mitigator)
        mit = Mitigator.load(args.mitigator)

    rng = np.random.default_rng(10_000 + seed * 100 + run)
    dt = 1.0 / args.cmd_hz
    lag_n = int(round(TWIN_ARM['delay_s'] * args.cmd_hz))
    a = np.exp(-dt / TWIN_ARM['tau_s']) if TWIN_ARM['tau_s'] > 0 else 0.0
    pos = np.zeros(6)
    pos[PAN], pos[LIFT] = HOME['pan'], HOME['lift']
    vel = np.zeros(6)
    pending = [np.zeros(6)] * lag_n
    lim_map, lim_guard = SoftLimiter(), SoftLimiter()   # mapper + controller-facing node
    t_cmd = np.arange(dt, t_end + 3.0, dt)       # mapper keeps going ~3 s after the run
    out = {k: [] for k in ('probs_t', 'probs', 'true_label_t', 'true_label', 'cmd_clean_t',
                           'cmd_clean', 'cmd_ctrl_t', 'cmd_ctrl',
                           'js_t', 'js_stamp', 'js_pos', 'js_vel')}
    k_dec = 0
    target_probs = np.eye(5)[4]
    new_probs = None
    t_last_dec = -1.0
    for t in t_cmd:
        while k_dec < len(t_dec) and t_dec[k_dec] <= t:
            p = probs[k_dec]
            out['probs_t'].append(t_dec[k_dec]); out['probs'].append(p)
            out['true_label_t'].append(t_dec[k_dec]); out['true_label'].append(int(truth_dec[k_dec]))
            target_probs = dfilt.step(p) if dfilt else p
            new_probs = p
            t_last_dec = t_dec[k_dec]
            k_dec += 1
        # command_mapper: top class, soft limits, 1 s timeout
        v = class_to_velocity(int(np.argmax(target_probs)), 5, args.speed) \
            if t - t_last_dec <= 1.0 else np.zeros(6)
        lim_map.update(pos)
        lim_guard.update(pos)
        v = lim_map.apply(v)
        out['cmd_clean_t'].append(t); out['cmd_clean'].append(v)
        if condition in ('raw', 'decision'):
            vc = v                                  # no command stage (decision: filtered upstream)
        elif red is not None:
            vc = red.step(v)
        else:
            vc, _ = mit.step(v, new_probs)
        new_probs = None
        vc = lim_guard.apply(vc)                    # controller-facing node enforces limits
        out['cmd_ctrl_t'].append(t + 0.001); out['cmd_ctrl'].append(vc)
        # arm: pure delay + first-order lag, integrate position
        pending.append(np.asarray(vc, float))
        c = pending.pop(0)
        vel = a * vel + (1 - a) * c
        pos = pos + vel * dt
        out['js_t'].append(t + 0.002); out['js_stamp'].append(t)
        out['js_pos'].append(pos.copy())
        out['js_vel'].append(vel + rng.normal(0, TWIN_ARM['vel_noise'], 6))

    sid = session_id(condition, run, seed, split)
    manifest = dict(source='twin', pipeline_version=PIPELINE_VERSION, twin_arm=TWIN_ARM, subject=subject, run=run, seed=seed,
                    jitter_source=JITTER_SOURCE, synthetic_jitter=False,
                    condition=condition, split=split,
                    decoder_model=model_desc, reducer_params=str(args.reducer),
                    mitigator_params=str(args.mitigator) if mit else '',
                    rates=dict(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz),
                    speed=args.speed, git_commit=git_commit(repo), notes=args.notes)
    streams = {k: np.asarray(v) for k, v in out.items()}
    path = save_session(Path(args.runs_dir) / 'sim' / sid, streams, manifest, args.runs_dir)
    acc = np.mean(np.argmax(streams['probs'], 1) == streams['true_label'])
    print(f'  {sid}: {len(t_cmd)} cmds, decision acc {acc:.2f}')
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--split', choices=['train', 'test'], required=True)
    ap.add_argument('--runs', type=int, nargs='*', default=None,
                    help='default: decoder train runs (train) / test runs (test)')
    ap.add_argument('--seeds', type=int, nargs='+', default=[0],
                    help='repeat index only (the replay is deterministic; no jitter is injected)')
    ap.add_argument('--conditions', nargs='+', default=['raw'],
                    choices=['raw', 'reduced', 'learned', 'decision', 'command'])
    ap.add_argument('--data-dir', default=str(DEFAULT_DATA_DIR))
    ap.add_argument('--model-dir', default=str(DEFAULT_MODEL_DIR))
    ap.add_argument('--runs-dir', default=str(DEFAULT_RUNS_DIR))
    ap.add_argument('--reducer', default=None, help='default models/jitter_reducer_S###.json')
    ap.add_argument('--mitigator', default=None, help='default models/jitter_mitigator_S###.json')
    ap.add_argument('--decision-hz', type=float, default=DECISION_HZ)
    ap.add_argument('--cmd-hz', type=float, default=CMD_HZ)
    ap.add_argument('--speed', type=float, default=0.3)
    ap.add_argument('--notes', default='')
    ap.add_argument('--arm-delay', type=float, default=None, help='s (default %g)' % TWIN_ARM['delay_s'])
    ap.add_argument('--arm-tau', type=float, default=None, help='s (default %g)' % TWIN_ARM['tau_s'])
    ap.add_argument('--vel-noise', type=float, default=None,
                    help='rad/s sd on logged joint velocity (default %g)' % TWIN_ARM['vel_noise'])
    args = ap.parse_args()
    import mne
    mne.set_log_level('ERROR')
    for k, a in (('delay_s', args.arm_delay), ('tau_s', args.arm_tau), ('vel_noise', args.vel_noise)):
        if a is not None:
            TWIN_ARM[k] = a              # e.g. the response fitted from Gazebo logs
    s3 = f'S{args.subject:03d}'
    args.reducer = args.reducer or str(Path(args.model_dir) / f'jitter_reducer_{s3}.json')
    args.mitigator = args.mitigator or str(Path(args.model_dir) / f'jitter_mitigator_{s3}.json')
    cfg = joblib.load(Path(args.model_dir) / f'csp_lda_{s3}.joblib')['config']
    runs = args.runs or (cfg['train_runs'] if args.split == 'train' else cfg['test_runs'])
    repo = Path(args.model_dir).resolve().parent
    t0 = time.time()
    print(f'TWIN (offline stand-in, not Gazebo): {args.split} runs {runs} seeds {args.seeds} '
          f'conditions {args.conditions}')
    for cond in args.conditions:
        for seed in args.seeds:
            for r in runs:
                run_session(r, seed, cond, args.split, args, repo)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
