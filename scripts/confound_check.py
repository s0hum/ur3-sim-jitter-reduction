#!/usr/bin/env python3
"""5-class vs per-task 3-class decoders: the run-drift confound check (Plan v3 §5.2).

Left/right and fists/feet come from different runs, so a 5-class decoder can
partly learn which RUN it is in (slow drift) instead of the movement. Per
subject and task this script measures, on the held-out test runs, with the
existing 5-class decoders (models/csp_lda_S###.joblib, nothing retrained) and
with newly trained per-task 3-class decoders (same windows, preprocessing,
CSP+LDA and rest balancing as train_decoder):

  acc5_within    5-class decoder scored as a 3-class problem inside each test run
                 (balanced accuracy over that run's 3 classes; a prediction from
                 the other task counts as wrong)
  acc3           per-task 3-class decoder (left/right/rest or fists/feet/rest),
                 trained on that task's training runs + R01, same test windows
  cross_task_pct % of cue windows the 5-class decoder labels as the OTHER task's
                 movement
  rest_same_task fraction of the 5-class decoder's false movement calls during
                 rest (T0) that name a movement of the run's OWN task. With no
                 run information this should be about 0.5; well above 0.5 means
                 the decoder knows which run it is in even when nothing is
                 happening (run-drift confound)

Across subjects: means, paired Wilcoxon (acc3 vs acc5_within), one-sample
Wilcoxon of rest_same_task against 0.5. Window-level (not streamed) scores.

  python3 scripts/confound_check.py --task executed [--subjects ...] [--jobs N]
"""
import argparse
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

try:
    import bci_pipeline  # noqa: F401
except ModuleNotFoundError:
    raise SystemExit('bci_pipeline not found. Run first:\n'
                     '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')

REPO = Path.home() / 'ur3-sim-jitter-reduction'
EXCLUDED = {88, 92, 100}
LEFT, RIGHT, FISTS, FEET, REST = 0, 1, 2, 3, 4
TASK_CLASSES = {'lr': (LEFT, RIGHT, REST), 'ff': (FISTS, FEET, REST)}
OTHER = {'lr': (FISTS, FEET), 'ff': (LEFT, RIGHT)}
RUNS = {'executed': dict(lr_train=[3, 7], ff_train=[5, 9], lr_test=11, ff_test=13),
        'imagined': dict(lr_train=[4, 8], ff_train=[6, 10], lr_test=12, ff_test=14)}


def balanced_acc(y, p, classes):
    accs = [np.mean(p[y == c] == c) for c in classes if np.any(y == c)]
    return float(np.mean(accs)) if accs else np.nan


def run_subject(job):
    subj, task = job
    import joblib
    import mne
    import warnings
    mne.set_log_level('ERROR')
    warnings.filterwarnings('ignore')
    from bci_pipeline.eeg_common import make_sos
    from bci_pipeline.train_decoder import balance_rest, build_pipeline, windows_for_run
    md = REPO / 'models' / ('' if task == 'executed' else 'imagined')
    s3 = f'S{subj:03d}'
    main = joblib.load(md / f'csp_lda_{s3}.joblib')
    cfg = main['config']
    sos = make_sos(cfg['sfreq'], cfg['band'], cfg['notch'])
    data_dir = str(REPO / 'data')
    n_csp = main['pipeline'].named_steps['csp'].n_components
    R = RUNS[task]
    win = {r: windows_for_run(data_dir, subj, r, cfg, sos)
           for r in R['lr_train'] + R['ff_train'] + [1, R['lr_test'], R['ff_test']]}
    out = dict(subject=s3)
    for t in ('lr', 'ff'):
        cls = TASK_CLASSES[t]
        X = np.concatenate([win[r][0] for r in R[f'{t}_train'] + [1]])
        L = np.concatenate([win[r][1] for r in R[f'{t}_train'] + [1]])
        G = np.concatenate([win[r][2] for r in R[f'{t}_train'] + [1]])
        keep = np.isin(L, cls)
        X, L, G = balance_rest(X[keep], L[keep], G[keep], np.random.default_rng(0))
        pipe3 = build_pipeline(n_csp).fit(X, L)
        Xt, Lt, _ = win[R[f'{t}_test']]
        p5 = main['pipeline'].predict(Xt)
        p3 = pipe3.predict(Xt)
        cue = Lt != REST
        rest_false = (Lt == REST) & (p5 != REST)
        same = np.isin(p5[rest_false], [c for c in cls if c != REST])
        out[t] = dict(acc5_within=balanced_acc(Lt, p5, cls), acc3=balanced_acc(Lt, p3, cls),
                      acc5_5class=balanced_acc(Lt, p5, range(5)),
                      cross_task_pct=float(100 * np.mean(np.isin(p5[cue], OTHER[t]))) if cue.any() else np.nan,
                      n_rest_false=int(rest_false.sum()),
                      rest_same_task=float(np.mean(same)) if rest_false.sum() >= 5 else np.nan,
                      n_test_windows=int(len(Lt)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--task', choices=['executed', 'imagined'], default='executed')
    ap.add_argument('--subjects', type=int, nargs='*', default=None)
    ap.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 2) - 1))
    args = ap.parse_args()
    t0 = time.time()
    from scipy.stats import wilcoxon
    suf = '' if args.task == 'executed' else '_imagined'
    md = REPO / 'models' / ('' if args.task == 'executed' else 'imagined')
    subs = [s for s in (args.subjects or range(1, 110))
            if s not in EXCLUDED and (md / f'csp_lda_S{s:03d}.joblib').exists()]
    out_dir = REPO / 'results' / f'confound_check{suf}'
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f'confound check: task={args.task}, {len(subs)} subjects, {args.jobs} worker(s)')
    rows, failed = [], []
    with ProcessPoolExecutor(max_workers=args.jobs) as ex:
        futs = {ex.submit(run_subject, (s, args.task)): s for s in subs}
        for i, f in enumerate(futs, 1):
            s = futs[f]
            try:
                r = f.result()
                rows.append(r)
                print(f'  [{i}/{len(subs)}] S{s:03d}  LR acc5 {r["lr"]["acc5_within"]:.2f} acc3 {r["lr"]["acc3"]:.2f}  '
                      f'FF acc5 {r["ff"]["acc5_within"]:.2f} acc3 {r["ff"]["acc3"]:.2f}', flush=True)
            except Exception as e:
                failed.append(s)
                print(f'  [{i}/{len(subs)}] S{s:03d} FAILED: {e!r}', flush=True)
    if not rows:
        raise SystemExit('no subject finished')

    def col(t, k):
        v = np.array([r[t][k] for r in rows], float)
        return v[~np.isnan(v)]

    def wp(d):
        d = d[d != 0]
        return float(wilcoxon(d).pvalue) if len(d) >= 5 else np.nan
    summ = {}
    for t in ('lr', 'ff'):
        d = np.array([r[t]['acc3'] - r[t]['acc5_within'] for r in rows], float)
        d = d[~np.isnan(d)]
        rs = col(t, 'rest_same_task')
        summ[t] = dict(acc5_within=float(col(t, 'acc5_within').mean()), acc3=float(col(t, 'acc3').mean()),
                       acc3_minus_acc5=float(d.mean()), p_acc=wp(d), n_better3=int(np.sum(d > 0)), n=len(d),
                       cross_task_pct=float(col(t, 'cross_task_pct').mean()),
                       rest_same_task=float(rs.mean()) if len(rs) else np.nan, n_rest=len(rs),
                       p_rest_vs_half=wp(rs - 0.5) if len(rs) else np.nan,
                       n_rest_above_half=int(np.sum(rs > 0.5)))
    name = {'lr': 'left/right (R11/R12)', 'ff': 'fists/feet (R13/R14)'}
    L = [f'# 5-class vs per-task 3-class decoders: run-drift confound ({args.task} task)', '',
         f'{len(rows)} subjects. Held-out test runs, window level. The 5-class decoders are the ones used '
         'everywhere else (not retrained); the 3-class decoders are trained here on the same task\'s training '
         'runs + R01 with the same preprocessing, windows, CSP+LDA and rest balancing. Chance for a 3-class '
         'balanced accuracy is 0.33.', '',
         '| test run | 5-class, scored within task | 3-class | difference (3 - 5) | Wilcoxon p | subjects 3-class better | '
         'cue windows called as the other task % | rest false calls naming own task (chance 0.5) | p vs 0.5 |',
         '|---|---|---|---|---|---|---|---|---|']
    for t in ('lr', 'ff'):
        x = summ[t]
        L.append(f'| {name[t]} | {x["acc5_within"]:.3f} | {x["acc3"]:.3f} | {x["acc3_minus_acc5"]:+.3f} | '
                 f'{x["p_acc"]:.3g} | {x["n_better3"]}/{x["n"]} | {x["cross_task_pct"]:.1f} | '
                 f'{x["rest_same_task"]:.2f} (n={x["n_rest"]}) | {x["p_rest_vs_half"]:.3g} |')
    L += ['', 'How to read it: if "rest false calls naming own task" is well above 0.5, the 5-class decoder can tell '
          'which run it is in during rest, i.e. it uses run-to-run drift. If "cue windows called as the other '
          'task" is low and the 3-class decoder is not better, the 5-class setup is not costing accuracy. '
          'Rest-same-task needs at least 5 false rest calls per subject and run; other subjects are left out.']
    if failed:
        L += ['', f'Failed subjects: {failed}']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(task=args.task, summary=summ, per_subject=rows,
                                                          failed=failed, created=time.strftime('%Y-%m-%dT%H:%M:%S')),
                                                     indent=1))
    for t in ('lr', 'ff'):
        x = summ[t]
        print(f'{t}: acc5 {x["acc5_within"]:.3f}  acc3 {x["acc3"]:.3f}  (p {x["p_acc"]:.3g})  cross-task '
              f'{x["cross_task_pct"]:.1f}%  rest-same-task {x["rest_same_task"]:.2f} (p {x["p_rest_vs_half"]:.3g})')
    print(f'report -> {out_dir / "summary.md"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
