#!/usr/bin/env python3
"""False activations during sustained rest (R02, eyes-closed baseline), across subjects.

R02 is all rest and is never used in training, so every movement the arm makes
during it is a false activation. One twin session per subject per condition
(raw / decision / command / reduced / learned), written by run_r02_twin.sh.

Per subject:
  decoder level  % of decisions that are not rest, and non-rest decision
                 onsets per minute (raw decoder argmax; same for every condition)
  arm level      false starts per minute, % of time moving, reversals per minute
                 (jitter_core.evaluate on the twin's joint velocity)
Across subjects: mean, and paired differences vs raw (95 % bootstrap CI,
Wilcoxon p, number of subjects that improved). Primary metric: false starts/min.

Caveat to report: R02 is eyes CLOSED (strong alpha), while the decoder's rest
training data includes R01 (eyes open) and task-run T0 (eyes open).

  python3 scripts/summarize_r02.py --task executed
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

from bci_pipeline.evaluate_sim import session_metrics
from bci_pipeline.simlog import find_sessions, git_commit, load_session
from bci_pipeline.summarize_subjects import boot_ci, wilcoxon_p

CONDS = ['raw', 'decision', 'command', 'reduced', 'learned']
LABELS = {'raw': 'raw decoder output', 'decision': 'decision filter only',
          'command': 'Butterworth command stage only', 'reduced': 'both stages (Phase 5)',
          'learned': 'learned mitigator'}
ARM = [('false_starts_per_min', 'false starts/min', -1, '{:.1f}'),
       ('rest_moving_pct', 'moving during rest %', -1, '{:.1f}'),
       ('reversals_per_min', 'reversals/min', -1, '{:.1f}')]
REST = 4
EXCLUDED = {88, 92, 100}


def decoder_level(s, decision_hz=4.0):
    pred = np.argmax(np.asarray(s['probs']), 1)
    active = pred != REST
    minutes = len(pred) / decision_hz / 60.0
    onsets = int(np.sum(np.diff(active.astype(int)) == 1) + (1 if len(active) and active[0] else 0))
    return dict(nonrest_pct=float(100 * active.mean()), dec_onsets_per_min=onsets / minutes,
                minutes=minutes)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--task', choices=['executed', 'imagined'], default='executed')
    ap.add_argument('--repo', default=str(Path.home() / 'ur3-sim-jitter-reduction'))
    ap.add_argument('--subjects', type=int, nargs='*', default=None)
    args = ap.parse_args()
    np.seterr(all='ignore')
    import warnings
    warnings.filterwarnings('ignore', category=RuntimeWarning)
    repo = Path(args.repo)
    suf = '' if args.task == 'executed' else '_imagined'
    sim_dir = repo / f'runs_twin_r02{suf}' / 'sim'
    out_dir = repo / 'results' / f'twin_r02{suf}'
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    rows, dec, problems = {}, {}, []
    for subj in (args.subjects or range(1, 110)):
        if subj in EXCLUDED:
            continue
        s3 = f'S{subj:03d}'
        paths = [p for p in find_sessions(sim_dir, split='test', subject=subj, source='twin')]
        if not paths:
            continue
        r = {}
        for p in paths:
            m, s = load_session(p)
            if int(m['run']) != 2:
                problems.append(f'{s3}: session {m["session_id"]} is run {m["run"]}, not R02')
                continue
            meas = session_metrics(s, 50.0, 0.3).get('measured')
            if meas is None:
                continue
            r[m['condition']] = {k: float(meas[k]) for k, *_ in ARM}
            if m['condition'] == 'raw':
                dec[s3] = decoder_level(s)
        missing = [c for c in CONDS if c not in r]
        if missing:
            problems.append(f'{s3}: missing {missing}')
        rows[s3] = r
        print(f'  {s3}: decoder non-rest {dec.get(s3, {}).get("nonrest_pct", np.nan):5.1f}%   '
              + '  '.join(f'{c} {r[c]["false_starts_per_min"]:.1f}' for c in CONDS if c in r)
              + '  false starts/min')
    complete = sorted(s for s in rows if all(c in rows[s] for c in CONDS) and s in dec)
    if not complete:
        raise SystemExit(f'no complete subjects in {sim_dir}')

    comps = {}
    for c in CONDS[1:]:
        res = {}
        for k, label, better, f in ARM:
            d = np.array([rows[s][c][k] - rows[s]['raw'][k] for s in complete])
            d = d[~np.isnan(d)]
            lo, hi = boot_ci(d)
            res[k] = dict(n=int(len(d)), mean=float(np.mean(d)) if len(d) else np.nan, lo=lo, hi=hi,
                          p=wilcoxon_p(d), n_better=int(np.sum(np.sign(d) == better)))
        comps[f'{c} - raw'] = res

    mean_dec = {k: float(np.mean([dec[s][k] for s in complete])) for k in ('nonrest_pct', 'dec_onsets_per_min', 'minutes')}
    L = [f'# False activations during sustained rest: R02 ({args.task} decoders, offline twin)', '',
         f'{len(complete)} subjects. R02 is the eyes-closed baseline (about {mean_dec["minutes"]:.1f} min, all rest), '
         'never used in training. Every movement is a false activation. Each subject\'s own '
         f'{args.task}-task decoder, Phase 5 reducer and twin-trained learned mitigator. Offline twin with '
         'the Gazebo-fitted arm. No synthetic jitter.', '',
         f'**Decoder level (raw argmax, mean over subjects):** {mean_dec["nonrest_pct"]:.1f} % of decisions '
         f'were not rest; {mean_dec["dec_onsets_per_min"]:.1f} non-rest decision onsets per minute.', '',
         '**Caveat:** R02 is eyes closed (strong alpha). The decoder\'s rest training data (R01 and task-run '
         'T0) is eyes open, so R02 may produce more false activations than eyes-open rest would.', '',
         '## Arm level, mean across subjects', '',
         '| condition | ' + ' | '.join(lbl for _, lbl, _, _ in ARM) + ' |', '|---' * (len(ARM) + 1) + '|']
    for c in CONDS:
        L.append(f'| {LABELS[c]} | ' + ' | '.join(
            f.format(np.nanmean([rows[s][c][k] for s in complete])) for k, _, _, f in ARM) + ' |')
    L += ['', '## Paired differences vs raw', '',
          'Mean per-subject difference, 95 % bootstrap CI, Wilcoxon signed-rank p, subjects better.', '']
    for name, res in comps.items():
        L += [f'### {name}', '', '| metric | mean diff | 95 % CI | p | better |', '|---|---|---|---|---|']
        for k, label, _, _ in ARM:
            x = res[k]
            L.append(f'| {label} | {x["mean"]:+.2f} | [{x["lo"]:+.2f}, {x["hi"]:+.2f}] | {x["p"]:.3f} | '
                     f'{x["n_better"]}/{x["n"]} |')
        L.append('')
    if problems:
        L += ['## Problems', ''] + [f'- {p}' for p in problems] + ['']
    L += ['Simulation only (offline twin), healthy subjects, offline replay.']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(
        task=args.task, subjects=complete, per_subject=rows, decoder_level=dec, comparisons=comps,
        problems=problems, created=time.strftime('%Y-%m-%dT%H:%M:%S'), git_commit=git_commit(repo)), indent=1))
    print(f'\n{len(complete)} subjects complete. Decoder non-rest {mean_dec["nonrest_pct"]:.1f}% of decisions')
    for c in CONDS:
        print(f'  {c:<9} false starts/min {np.nanmean([rows[s][c]["false_starts_per_min"] for s in complete]):.1f}')
    for p in problems:
        print('  PROBLEM', p)
    print(f'report -> {out_dir / "summary.md"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
