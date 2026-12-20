#!/usr/bin/env python3
"""RQ1 add-on: the decoder-error -> motion relation WITHIN subjects.

The main RQ1 analysis (rq1_analysis.py) has one point per subject x task, so its
spread comes from differences BETWEEN people. The RQ3 sweep (rq3_sweep.py) gives
27 more operating points per subject x task: the same EEG and decoder, with 27
decision-filter settings, each producing a different filtered decision stream.
This script asks, within each subject x task:

  when a filter setting gives a better filtered decision stream (higher Cohen's
  kappa vs the cue), does the arm move better?

Per subject x task (27 settings): Spearman rho and the linear slope of each motion
metric against filtered kappa. Across subjects: median rho, share of subjects with
rho in the "better" direction, Wilcoxon signed-rank test of rho against 0, and a
bootstrap 95 % CI of the median slope (subjects resampled). Pooled within-subject
view: kappa and the motion metric centred on each subject x task mean.

Caveat (say it when reporting): unlike between-subject differences, a filter
setting also changes the motion directly (a long dwell or strong smoothing adds
delay whatever the decisions are), so this is "how well filtered-decision kappa
predicts motion", not decoder quality alone.

Needs results/twin_rq3*/sweep.csv with the filt_kappa column (rq3_sweep.py, 2026-12-20 or later).

  python3 scripts/rq1_within.py
"""
import csv
import json
import time
from pathlib import Path

import numpy as np

REPO = Path.home() / 'ur3-sim-jitter-reduction'
TASKS = {'executed': '', 'imagined': '_imagined'}
YS = [('correct_pct', 'correct direction %', +1), ('false_starts_per_min', 'false starts / min', -1),
      ('latency_s', 'latency (s)', -1), ('dir_precision', 'direction precision', +1),
      ('sparc', 'SPARC', +1)]
X = 'filt_kappa'


def load():
    data = {}
    for task, suf in TASKS.items():
        f = REPO / 'results' / f'twin_rq3{suf}' / 'sweep.csv'
        if not f.exists():
            raise SystemExit(f'{f} missing: run scripts/rq3_sweep.py --task {task}')
        with open(f) as fh:
            rows = list(csv.DictReader(fh))
        if X not in rows[0]:
            raise SystemExit(f'{f} has no {X} column: re-run scripts/rq3_sweep.py --task {task} (updated version)')
        for r in rows:
            if r['setting'] == 'trained':
                continue
            data.setdefault((r['subject'], task), []).append({k: float(v) if k not in ('subject', 'setting') else v
                                                               for k, v in r.items()})
    return data


def main():
    from scipy.stats import spearmanr, wilcoxon
    import warnings
    warnings.filterwarnings('ignore')
    t0 = time.time()
    data = load()
    out_dir = REPO / 'results' / 'rq1_within'
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    res = {}
    for task in TASKS:
        keys = sorted(k for k in data if k[1] == task)
        res[task] = {}
        for yk, lab, better in YS:
            rhos, slopes = [], []
            for key in keys:
                pts = [(p[X], p[yk]) for p in data[key] if np.isfinite(p[X]) and np.isfinite(p[yk])]
                if len(pts) < 8:
                    continue
                x, y = map(np.array, zip(*pts))
                if np.ptp(x) < 1e-6 or np.ptp(y) < 1e-9:
                    continue
                rhos.append(spearmanr(x, y)[0])
                slopes.append(np.polyfit(x, y, 1)[0])
            rhos, slopes = np.array(rhos), np.array(slopes)
            ok = np.isfinite(rhos)
            rhos, slopes = rhos[ok], slopes[ok]
            boot = [np.median(rng.choice(slopes, len(slopes))) for _ in range(2000)] if len(slopes) else [np.nan]
            res[task][yk] = dict(n=int(len(rhos)), median_rho=float(np.median(rhos)) if len(rhos) else np.nan,
                                 share_better=float(np.mean(np.sign(rhos) == better)) if len(rhos) else np.nan,
                                 p_rho=float(wilcoxon(rhos).pvalue) if len(rhos) >= 5 else np.nan,
                                 median_slope=float(np.median(slopes)) if len(slopes) else np.nan,
                                 slope_ci=[float(v) for v in np.percentile(boot, [2.5, 97.5])])
    # figure: centred within subject x task
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
    COL = {'executed': '#257de0', 'imagined': '#f47230'}
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': TXT2,
                         'xtick.color': TXT2, 'ytick.color': TXT2, 'axes.labelcolor': TXT})
    show = YS[:3] + [YS[4]]
    fig, axes = plt.subplots(1, len(show), figsize=(14, 4))
    for ax, (yk, lab, better) in zip(axes, show):
        for task in TASKS:
            xs, ys = [], []
            for key in (k for k in data if k[1] == task):
                pts = [(p[X], p[yk]) for p in data[key] if np.isfinite(p[X]) and np.isfinite(p[yk])]
                if len(pts) < 8:
                    continue
                x, y = map(np.array, zip(*pts))
                xs.append(x - x.mean()); ys.append(y - y.mean())
            xs, ys = np.concatenate(xs), np.concatenate(ys)
            ax.scatter(xs, ys, s=4, color=COL[task], alpha=0.18, lw=0, zorder=2)
            bins = np.quantile(xs, np.linspace(0, 1, 13))
            mid = 0.5 * (bins[1:] + bins[:-1])
            mean = [np.mean(ys[(xs >= a) & (xs <= b)]) for a, b in zip(bins[:-1], bins[1:])]
            r = res[task][yk]
            ax.plot(mid, mean, color=COL[task], lw=2, zorder=3,
                    label=f'{task}: median rho {r["median_rho"]:+.2f}')
        ax.axhline(0, color=TXT2, lw=0.6, zorder=1); ax.axvline(0, color=TXT2, lw=0.6, zorder=1)
        ax.set_title(lab, loc='left', fontsize=10, color=TXT)
        ax.set_xlabel("filtered-decision kappa\n(minus subject mean)")
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(color=GRID, lw=0.6, zorder=0); ax.tick_params(length=0)
        ax.legend(frameon=False, fontsize=7.5, loc='best')
    axes[0].set_ylabel('motion metric (minus subject mean)')
    fig.text(0.01, 0.01, 'Within each subject x task: 27 decision-filter settings on the same EEG and decoder (offline twin). '
             'Dots: settings, centred on the subject x task mean. Lines: binned means.', fontsize=7.5, color=TXT2,
             ha='left', va='bottom')
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    for ext in ('png', 'svg', 'pdf'):
        fig.savefig(out_dir / f'fig_rq1_within.{ext}', dpi=300 if ext == 'png' else None, facecolor='white')
    plt.close(fig)

    L = ['# RQ1 add-on: decoder quality vs motion within subjects', '',
         'Source: the RQ3 sweep (27 decision-filter settings per subject x task, same EEG and decoder, offline twin). '
         'x = Cohen\'s kappa of the filtered decision stream. For each subject x task: Spearman rho and linear slope '
         'across the 27 settings. Across subjects: median rho, share of subjects whose rho points the "better" way, '
         'Wilcoxon signed-rank p of rho against 0, median slope with bootstrap 95 % CI (subjects resampled).', '',
         '**Caveat:** a filter setting also changes the motion directly (dwell and smoothing add delay whatever the '
         'decisions are), so this measures how well filtered-decision kappa predicts motion, not decoder quality alone.', '']
    for task in TASKS:
        L += [f'## {task}', '', '| motion metric | subjects | median rho | share in the better direction | Wilcoxon p | '
              'median slope (per 1.0 kappa) [95 % CI] |', '|---|---|---|---|---|---|']
        for yk, lab, _ in YS:
            r = res[task][yk]
            L.append(f'| {lab} | {r["n"]} | {r["median_rho"]:+.2f} | {100 * r["share_better"]:.0f} % | {r["p_rho"]:.2g} | '
                     f'{r["median_slope"]:+.2f} [{r["slope_ci"][0]:+.2f}, {r["slope_ci"][1]:+.2f}] |')
        L.append('')
    L += ['Figure: `fig_rq1_within.png`. Subjects with too little variation across settings (fewer than 8 valid points '
          'or a constant metric) are left out of that metric.']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(results=res, x=X,
                                                          created=time.strftime('%Y-%m-%dT%H:%M:%S')), indent=1))
    for task in TASKS:
        for yk, lab, _ in YS:
            r = res[task][yk]
            print(f'  {task:<9} {lab:<22} median rho {r["median_rho"]:+.2f}  better {100 * r["share_better"]:.0f}%  '
                  f'p {r["p_rho"]:.2g}  (n={r["n"]})')
    print(f'report -> {out_dir / "summary.md"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
