#!/usr/bin/env python3
"""Paper figures from the all-subject twin run (results/twin_subjects*/summary.json).

    python3 scripts/make_paper_figures.py                       # executed task
    python3 scripts/make_paper_figures.py --task imagined       # after TASK=imagined run

Writes to results/figures/ (suffix _imagined for the imagined task):
  fig2_mitigation_tradeoff   per-subject change vs raw for the primary + movement metrics
  fig3_decoder_vs_motion     RQ1: raw decoder quality vs raw arm-motion quality
  fig4_by_decoder_quality    cost of each mitigator by decoder-quality third
  figures_stats.json         every number drawn, so captions can cite them
Static PNG (300 dpi) + SVG. Subject = unit of replication; CIs are 95 % bootstrap over subjects.
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import spearmanr, wilcoxon

REPO = Path(__file__).resolve().parent.parent

# validated default categorical slots (dataviz reference palette, light mode)
BUTTER, LEARN, RAW = '#257de0', '#f47230', '#666666'
TEXT, TEXT2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#999999',
    'axes.labelcolor': TEXT, 'xtick.color': TEXT2, 'ytick.color': TEXT2,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True,
    'grid.color': GRID, 'grid.linewidth': 0.6, 'axes.axisbelow': True,
    'axes.titlesize': 9.5, 'axes.titleweight': 'bold', 'axes.titlecolor': TEXT,
})

# metric key, label, sign of "better" (+1 higher is better)
METRICS = [('correct_pct', 'Correct direction (pts)', +1),
           ('dir_precision', 'Direction precision', +1),
           ('latency_s', 'Latency (s)', -1),
           ('cue_moving_pct', 'Moving during cues (pts)', +1),
           ('false_starts_per_min', 'False starts / min', -1),
           ('sparc', 'Smoothness (SPARC)', +1)]


def boot_ci(x, n=5000, seed=0):
    x = x[np.isfinite(x)]
    if len(x) < 2:
        return np.nan, np.nan
    rng = np.random.default_rng(seed)
    m = rng.choice(x, (n, len(x))).mean(1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def load(task):
    suf = '' if task == 'executed' else f'_{task}'
    p = REPO / 'results' / f'twin_subjects{suf}' / 'summary.json'
    d = json.loads(p.read_text())['per_subject']
    subs = sorted(d)

    def g(cond, key):
        return np.array([np.nan if d[s].get(cond, {}).get(key) is None else d[s][cond][key]
                         for s in subs], float)
    return subs, g, suf


def save(fig, out, name):
    for ext in ('png', 'svg'):
        fig.savefig(out / f'{name}.{ext}', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def fig_tradeoff(g, n, out, name, task, stats):
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.6))
    rng = np.random.default_rng(1)
    for ax, (k, label, better) in zip(axes.flat, METRICS):
        scale = 1.0
        for i, (cond, col, nm) in enumerate(((('reduced', BUTTER, 'Butterworth')),
                                             (('learned', LEARN, 'Learned')))):
            dlt = (g(cond, k) - g('raw', k)) * scale
            ok = np.isfinite(dlt)
            xs = i + rng.uniform(-0.18, 0.18, ok.sum())
            ax.scatter(xs, dlt[ok], s=9, color=col, alpha=0.35, linewidths=0)
            m, (lo, hi) = float(np.nanmean(dlt)), boot_ci(dlt)
            ax.errorbar(i, m, yerr=[[m - lo], [hi - m]], fmt='o', color=col, ms=6,
                        mec='white', mew=1.5, elinewidth=2, capsize=0, zorder=5)
            nb = int(np.sum(np.sign(dlt[ok]) == better))
            p = wilcoxon(dlt[ok]).pvalue if ok.sum() >= 5 else np.nan
            stats.setdefault('tradeoff', {}).setdefault(nm, {})[k] = dict(
                mean=m, ci=[lo, hi], n_better=nb, n=int(ok.sum()), wilcoxon_p=float(p))
            ax.annotate(f'{m:+.2f}' if abs(m) < 10 else f'{m:+.1f}', (i + 0.26, m), va='center',
                        fontsize=8, color=TEXT)
        ax.axhline(0, color='#999999', lw=1, zorder=1)
        ax.set_xticks([0, 1], ['Butterworth', 'Learned'])
        ax.set_xlim(-0.5, 1.75)
        ax.set_title(f'{label} {"↑" if better > 0 else "↓"}', loc='left')
        ax.grid(axis='x', visible=False)
    fig.suptitle(f'Change vs raw decoder output, per subject (n = {n}, {task} movement)',
                 x=0.01, ha='left', fontsize=10.5, fontweight='bold', color=TEXT)
    fig.text(0.01, -0.02, 'Dots: subjects. Marker + bar: mean and 95 % bootstrap CI over subjects. '
             'Arrow = better direction. Offline twin, held-out runs, real decoder output.',
             fontsize=7.5, color=TEXT2)
    fig.tight_layout()
    save(fig, out, name)


def fig_rq1(g, n, out, name, task, stats):
    x = g('raw', 'dir_precision')
    panels = [('wrong_pct', 'Wrong-direction time (%)'), ('reversals_per_min', 'Reversals / min'),
              ('false_starts_per_min', 'False starts / min'), ('sparc', 'Smoothness, SPARC')]
    fig, axes = plt.subplots(1, 4, figsize=(9.6, 2.7), sharex=True)
    for ax, (k, label) in zip(axes, panels):
        y = g('raw', k)
        ok = np.isfinite(x) & np.isfinite(y)
        ax.scatter(x[ok], y[ok], s=14, color=BUTTER, alpha=0.7, linewidths=0.6, edgecolors='white')
        r, p = spearmanr(x[ok], y[ok])
        stats.setdefault('rq1', {})[k] = dict(spearman_rho=float(r), p=float(p), n=int(ok.sum()))
        ax.axvline(0.25, color='#999999', lw=1, ls=(0, (3, 3)))
        ax.set_title(label, loc='left')
        ptxt = 'p < 0.001' if p < 0.001 else f'p = {p:.2f}'
        ax.text(0.97, 0.96, f'ρ = {r:+.2f}\n{ptxt}', transform=ax.transAxes, ha='right', va='top',
                fontsize=8, color=TEXT)
        ax.set_xlabel('Decoder direction precision (raw)')
    axes[0].text(0.255, axes[0].get_ylim()[1], ' chance', fontsize=7, color=TEXT2, va='top')
    fig.suptitle(f'RQ1: decoder quality vs arm motion, no mitigation (n = {n} subjects, {task} movement)',
                 x=0.01, ha='left', fontsize=10.5, fontweight='bold', color=TEXT)
    fig.text(0.01, -0.06, 'Each dot is one subject. Spearman ρ. Dashed line: chance precision for '
             '4 directions (0.25).', fontsize=7.5, color=TEXT2)
    fig.tight_layout()
    save(fig, out, name)


def fig_terciles(g, out, name, task, stats):
    q = g('raw', 'dir_precision')
    cuts = np.nanpercentile(q, [100 / 3, 200 / 3])
    groups = [('Lowest third', q <= cuts[0]), ('Middle third', (q > cuts[0]) & (q <= cuts[1])),
              ('Highest third', q > cuts[1])]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))
    for ax, (k, label) in zip(axes, (('correct_pct', 'Correct-direction time vs raw (points) ↑'),
                                     ('latency_s', 'Latency vs raw (s) ↓'))):
        for j, (cond, col, nm) in enumerate((('reduced', BUTTER, 'Butterworth'),
                                             ('learned', LEARN, 'Learned'))):
            for i, (gname, m) in enumerate(groups):
                dlt = (g(cond, k) - g('raw', k))[m]
                mu, (lo, hi) = float(np.nanmean(dlt)), boot_ci(dlt)
                x = i + (j - 0.5) * 0.34
                ax.bar(x, mu, width=0.3, color=col, edgecolor='white', linewidth=1)
                ax.errorbar(x, mu, yerr=[[mu - lo], [hi - mu]], color=TEXT, lw=1, capsize=0)
                stats.setdefault('by_decoder_quality', {}).setdefault(nm, {}).setdefault(k, {})[gname] = dict(
                    mean=mu, ci=[lo, hi], n=int(np.isfinite(dlt).sum()),
                    raw_precision_mean=float(np.nanmean(q[m])))
        ax.axhline(0, color='#999999', lw=1)
        ax.set_xticks(range(3), [f'{gn}\n(precision {np.nanmean(q[m]):.2f})' for gn, m in groups], fontsize=7.5)
        ax.set_title(label, loc='left')
        ax.grid(axis='x', visible=False)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (BUTTER, LEARN)]
    axes[0].legend(handles, ['Butterworth', 'Learned'], frameon=False, fontsize=8, loc='lower left')
    fig.suptitle(f'Cost of mitigation by decoder quality ({task} movement, subjects split into thirds)',
                 x=0.01, ha='left', fontsize=10.5, fontweight='bold', color=TEXT)
    fig.text(0.01, -0.05, 'Bars: mean change vs raw decoder output; lines: 95 % bootstrap CI over subjects.',
             fontsize=7.5, color=TEXT2)
    fig.tight_layout()
    save(fig, out, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--task', default='executed', choices=['executed', 'imagined'])
    args = ap.parse_args()
    subs, g, suf = load(args.task)
    out = REPO / 'results' / 'figures'
    out.mkdir(parents=True, exist_ok=True)
    stats = dict(task=args.task, n_subjects=len(subs))
    fig_tradeoff(g, len(subs), out, f'fig2_mitigation_tradeoff{suf}', args.task, stats)
    fig_rq1(g, len(subs), out, f'fig3_decoder_vs_motion{suf}', args.task, stats)
    fig_terciles(g, out, f'fig4_by_decoder_quality{suf}', args.task, stats)
    (out / f'figures_stats{suf}.json').write_text(json.dumps(stats, indent=2))
    print(f'wrote fig2-4 (.png, .svg) and figures_stats{suf}.json to {out}')


if __name__ == '__main__':
    main()
