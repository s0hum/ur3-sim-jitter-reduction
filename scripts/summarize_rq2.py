#!/usr/bin/env python3
"""RQ2 ablation across subjects: what each mitigation stage does on its own.

Five closed-loop conditions per subject, all on the same real decoder output,
offline twin with the Gazebo-fitted arm (no synthetic jitter):

  raw       no mitigation                         runs_twin{suf}/sim       (existing)
  decision  decision filter only (EMA/threshold)  runs_twin_rq2{suf}/sim   (new)
  command   Butterworth command stage only        runs_twin_rq2{suf}/sim   (new)
  reduced   both stages (Phase 5)                 runs_twin{suf}/sim       (existing)
  learned   learned mitigator                     runs_twin{suf}/sim       (existing)

Metrics: evaluate_sim.session_metrics on the measured (twin) joint velocity,
mean over the held-out test runs. Subject = unit of replication; paired
differences with 95 % bootstrap CI, Wilcoxon signed-rank p and Holm correction
over the three primary metrics (same helpers as summarize_subjects).

Also checks that the recomputed raw / reduced / learned numbers match
results/twin_subjects{suf}/S###/sim_mitigation_S###.json.

  python3 scripts/summarize_rq2.py --task executed
  python3 scripts/summarize_rq2.py --task imagined
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

from bci_pipeline.evaluate_sim import session_metrics
from bci_pipeline.simlog import find_sessions, git_commit, load_session
from bci_pipeline.summarize_subjects import KEY, PRIMARY, boot_ci, wilcoxon_p

CONDS = ['raw', 'decision', 'command', 'reduced', 'learned']
LABELS = {'raw': 'raw decoder output', 'decision': 'decision filter only',
          'command': 'Butterworth command stage only', 'reduced': 'both stages (Phase 5)',
          'learned': 'learned mitigator'}
COMPS = [('raw', 'decision'), ('raw', 'command'), ('raw', 'reduced'),
         ('decision', 'reduced'), ('command', 'reduced'), ('reduced', 'learned')]
EXCLUDED = {88, 92, 100}


def subject_metrics(paths, fs=50.0, speed=0.3):
    """{condition: {metric: mean over test runs}} for one subject's sessions."""
    per = {}
    for p in paths:
        m, s = load_session(p)
        if m.get('source') != 'twin':
            raise SystemExit(f'{p}: source {m.get("source")}, expected twin')
        meas = session_metrics(s, fs, speed).get('measured')
        if meas is not None:
            per.setdefault(m['condition'], []).append(meas)
    return {c: {k: float(np.nanmean([x[k] for x in v])) for k, *_ in KEY} for c, v in per.items()}


def paired(rows, subs, a, b):
    out = {}
    for k, label, better, f in KEY:
        d = np.array([rows[s][b][k] - rows[s][a][k] for s in subs if a in rows[s] and b in rows[s]])
        d = d[~np.isnan(d)]
        lo, hi = boot_ci(d)
        out[k] = dict(n=int(len(d)), mean=float(np.mean(d)) if len(d) else np.nan, lo=lo, hi=hi,
                      p=wilcoxon_p(d), n_better=int(np.sum(np.sign(d) == better)))
    ps = sorted((out[k]['p'], k) for k in PRIMARY if not np.isnan(out[k]['p']))
    run = 0.0
    for i, (p, k) in enumerate(ps):
        run = max(run, min(1.0, (len(ps) - i) * p))
        out[k]['p_holm'] = run
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--task', choices=['executed', 'imagined'], default='executed')
    ap.add_argument('--repo', default=str(Path.home() / 'ur3-sim-jitter-reduction'))
    ap.add_argument('--subjects', type=int, nargs='*', default=None,
                    help='only these subjects (default: every subject with twin test sessions)')
    args = ap.parse_args()
    np.seterr(all='ignore')
    import warnings
    warnings.filterwarnings('ignore', category=RuntimeWarning)
    repo = Path(args.repo)
    suf = '' if args.task == 'executed' else '_imagined'
    base_dir, rq2_dir = repo / f'runs_twin{suf}' / 'sim', repo / f'runs_twin_rq2{suf}' / 'sim'
    prev_dir = repo / 'results' / f'twin_subjects{suf}'
    out_dir = repo / 'results' / f'twin_rq2{suf}'
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    rows, problems, max_dev = {}, [], 0.0
    for subj in (args.subjects or range(1, 110)):
        if subj in EXCLUDED:
            continue
        s3 = f'S{subj:03d}'
        paths = find_sessions(base_dir, split='test', subject=subj, source='twin') \
            + find_sessions(rq2_dir, split='test', subject=subj, source='twin')
        if not paths:
            continue
        r = subject_metrics(paths)
        missing = [c for c in CONDS if c not in r]
        if missing:
            problems.append(f'{s3}: missing conditions {missing}')
        rows[s3] = r
        # consistency with the earlier per-subject report
        pj = prev_dir / s3 / f'sim_mitigation_{s3}.json'
        if pj.exists():
            cl = json.loads(pj.read_text())['closed_loop']
            for c in ('raw', 'reduced', 'learned'):
                if c in r and c in cl and 'measured' in cl[c]:
                    for k in ('correct_pct', 'false_starts_per_min'):
                        old = cl[c]['measured'].get(k, [np.nan])[0]
                        if old is not None and not np.isnan(old) and not np.isnan(r[c][k]):
                            max_dev = max(max_dev, abs(old - r[c][k]))
        print(f'  {s3}: ' + '  '.join(f'{c} {r[c]["correct_pct"]:.1f}%' for c in CONDS if c in r))
    subs = sorted(rows)
    if not subs:
        raise SystemExit(f'no twin test sessions found in {base_dir} / {rq2_dir}')
    complete = [s for s in subs if all(c in rows[s] for c in CONDS)]

    comps = {f'{b} - {a}': paired(rows, complete, a, b) for a, b in COMPS}

    L = [f'# RQ2 ablation across subjects ({args.task} task, offline twin)', '',
         f'{len(complete)} subjects with all five conditions ({len(subs)} found). Held-out runs, real '
         'decoder output, no synthetic jitter. Offline twin with the Gazebo-fitted arm (checked against '
         'Gazebo on S001 and S002, executed task). Metrics on the arm\'s joint velocity, mean over the '
         'test runs per subject. Decision filter and command stage use each subject\'s trained Phase 5 '
         'parameters, so "both stages" is the existing `reduced` condition.', '',
         f'Consistency check: recomputed raw / reduced / learned values differ from the per-subject '
         f'reports by at most {max_dev:.3g} (correct dir % and false starts/min).', '',
         '## Mean across subjects', '',
         '| condition | ' + ' | '.join(lbl for _, lbl, _, _ in KEY) + ' |',
         '|---' * (len(KEY) + 1) + '|']
    for c in CONDS:
        vals = [np.nanmean([rows[s][c][k] for s in complete]) for k, *_ in KEY]
        L.append(f'| {LABELS[c]} | ' + ' | '.join(f.format(v) for v, (_, _, _, f) in zip(vals, KEY)) + ' |')
    L += ['', '## Paired differences across subjects', '',
          'Mean of the per-subject difference, 95 % bootstrap CI over subjects, Wilcoxon signed-rank p, '
          'Holm-corrected p over the three primary metrics (correct dir %, direction precision, latency), '
          'and how many subjects moved in the better direction.', '']
    for name, res in comps.items():
        L += [f'### {name}', '', '| metric | mean diff | 95 % CI | p | Holm p | better |',
              '|---|---|---|---|---|---|']
        for k, label, better, f in KEY:
            x = res[k]
            ph = f'{x["p_holm"]:.3f}' if 'p_holm' in x else '–'
            L.append(f'| {label} | {x["mean"]:+.3f} | [{x["lo"]:+.3f}, {x["hi"]:+.3f}] | '
                     f'{x["p"]:.3f} | {ph} | {x["n_better"]}/{x["n"]} |')
        L.append('')
    if problems:
        L += ['## Problems', ''] + [f'- {p}' for p in problems] + ['']
    L += ['Simulation only (offline twin), healthy subjects, offline replay.']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(
        task=args.task, subjects=complete, per_subject=rows, comparisons=comps, problems=problems,
        max_dev_vs_previous=max_dev, created=time.strftime('%Y-%m-%dT%H:%M:%S'),
        git_commit=git_commit(repo)), indent=1))
    print(f'\n{len(complete)}/{len(subs)} subjects complete; max deviation vs previous reports {max_dev:.3g}')
    for p in problems:
        print('  PROBLEM', p)
    for name, res in comps.items():
        print(f'{name:<20} ' + '  '.join(f'{k} {res[k]["mean"]:+.2f}' for k in PRIMARY))
    print(f'report -> {out_dir / "summary.md"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
