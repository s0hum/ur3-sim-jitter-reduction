#!/usr/bin/env python3
"""Per-stage latency from the Gazebo logs (Plan v3: measure once per configuration).

For every cue trial (left / right / fists / feet) in the Gazebo test sessions in
runs/sim/ (default: the current S001 re-run and S002, pipeline v3), it finds the
first time each stage of the chain points the arm the cued way:

  t_dec    first decoder decision (/bci/probs argmax) equal to the cued class
  t_clean  first mapper command (/bci/cmd_clean) in the cued direction
           (in reduced runs this includes the decision filter)
  t_ctrl   first controller command (/forward_velocity_controller/commands) at
           >= 50 % of the cued velocity (includes the command stage / mitigator)
  t_arm    first measured joint velocity (/joint_states) at >= 50 % of the cued
           velocity

and reports, per subject x condition, the median delay of each stage:
  decoder (cue -> t_dec, includes the 2 s window), mapper + decision filter
  (t_dec -> t_clean), command stage (t_clean -> t_ctrl), arm (t_ctrl -> t_arm),
  and total (cue -> t_arm), over trials where every stage got there within the
  cue (+1 s). Times are logger arrival times (ROS clock).

  python3 scripts/stage_latency.py [--since 20261220]
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

try:
    import bci_pipeline  # noqa: F401
except ModuleNotFoundError:
    raise SystemExit('bci_pipeline not found. Run first:\n'
                     '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')
from bci_pipeline.jitter_core import class_to_velocity
from bci_pipeline.simlog import find_sessions, load_session

REPO = Path.home() / 'ur3-sim-jitter-reduction'
REST, SPEED = 4, 0.3
STAGES = ['decoder', 'mapper_and_decision_filter', 'command_stage', 'arm', 'total']


def first_true(t, ok, t0, t1):
    sel = (t >= t0) & (t <= t1) & ok
    return float(t[sel][0]) if sel.any() else np.nan


def trials(s):
    t, y = np.asarray(s['true_label_t']), np.asarray(s['true_label']).astype(int)
    ch = np.flatnonzero(np.diff(y) != 0) + 1
    starts = np.r_[0, ch]
    ends = np.r_[ch, len(y)]
    for a, b in zip(starts, ends):
        if y[a] != REST:
            yield int(y[a]), float(t[a]), float(t[b - 1]) + 1.0


def along(v, ideal):
    return (np.asarray(v) @ ideal) / float(ideal @ ideal)


def session_latency(s):
    rows = []
    pt, P = np.asarray(s['probs_t']), np.asarray(s['probs'])
    am = np.argmax(P, 1)
    for cls, t0, t1 in trials(s):
        ideal = np.asarray(class_to_velocity(cls, 5, SPEED), float)
        td = first_true(pt, am == cls, t0, t1)
        tc = first_true(np.asarray(s['cmd_clean_t']), along(s['cmd_clean'], ideal) > 0.5, t0, t1)
        tk = first_true(np.asarray(s['cmd_ctrl_t']), along(s['cmd_ctrl'], ideal) > 0.5, t0, t1)
        ta = first_true(np.asarray(s['js_t']), along(s['js_vel'], ideal) > 0.5, t0, t1) \
            if len(s.get('js_t', [])) else np.nan
        rows.append(dict(decoder=td - t0, mapper_and_decision_filter=tc - td, command_stage=tk - tc,
                         arm=ta - tk, total=ta - t0))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--runs-dir', default=str(REPO / 'runs'))
    ap.add_argument('--since', default='20261220',
                    help='only sessions whose id starts at or after this (default: today\'s S002 + S001 re-run)')
    args = ap.parse_args()
    paths = [p for p in find_sessions(Path(args.runs_dir) / 'sim', split='test', source='gazebo')
             if p.name[:13] >= args.since]
    if not paths:
        raise SystemExit('no Gazebo test sessions found')
    by = {}
    for p in paths:
        m, s = load_session(p)
        by.setdefault((int(m['subject']), m['condition']), []).append((p.name, session_latency(s)))
    out_dir = REPO / 'results' / 'latency_gazebo'
    out_dir.mkdir(parents=True, exist_ok=True)
    res = {}
    L = ['# Per-stage latency (Gazebo, pipeline v3)', '',
         'Median seconds over cue trials where every stage reached the cued direction within the cue (+1 s). '
         'Decoder = cue onset to first correct decision (includes the 2 s EEG window); mapper + decision filter = '
         'decision to mapper command; command stage = mapper command to controller command at >= 50 % of the cued '
         'velocity (0 for raw); arm = controller command to measured joint velocity at >= 50 %. '
         'Times are logger arrival times. Sessions: ' + ', '.join(sorted(n for v in by.values() for n, _ in v)) + '.', '',
         '| subject | condition | trials used / cue trials | ' + ' | '.join(STAGES) + ' |',
         '|---' * (len(STAGES) + 3) + '|']
    order = {'raw': 0, 'reduced': 1, 'learned': 2}
    for (subj, cond) in sorted(by, key=lambda k: (k[0], order.get(k[1], 9))):
        rows = [r for _, rr in by[(subj, cond)] for r in rr]
        ok = [r for r in rows if all(np.isfinite(r[k]) for k in STAGES)]
        med = {k: float(np.median([r[k] for r in ok])) if ok else np.nan for k in STAGES}
        res[f'S{subj:03d}_{cond}'] = dict(n_used=len(ok), n_trials=len(rows), median_s=med,
                                          sessions=[n for n, _ in by[(subj, cond)]])
        L.append(f'| S{subj:03d} | {cond} | {len(ok)} / {len(rows)} | '
                 + ' | '.join(f'{med[k]:.2f}' for k in STAGES) + ' |')
        print(f'S{subj:03d} {cond:<8} {len(ok):>2}/{len(rows)} trials  '
              + '  '.join(f'{k} {med[k]:.2f}' for k in STAGES))
    L += ['', 'Trials where any stage never reached the cued direction are left out, so the sets of trials differ '
          'between conditions; compare conditions with that in mind. Gazebo velocity-mode arm (fitted lag about 0).']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(results=res, since=args.since,
                                                          created=time.strftime('%Y-%m-%dT%H:%M:%S')), indent=1))
    print(f'report -> {out_dir / "summary.md"}')


if __name__ == '__main__':
    main()
