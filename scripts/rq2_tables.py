#!/usr/bin/env python3
"""RQ2 paper tables and figure: what each mitigation stage contributes.

Reads the per-subject results already computed (nothing is re-simulated):
  results/twin_rq2{,_imagined}/summary.json   five closed-loop conditions, held-out runs
  results/twin_r02{,_imagined}/summary.json   R02 sustained rest (false activations)

Writes results/rq2_paper/:
  table1_means.md / .csv     mean [95 % bootstrap CI] per condition, both tasks
  table2_vs_raw.md / .csv    each stage vs raw: mean paired difference [95 % CI],
                             Cohen's dz, Wilcoxon p, Holm p (over the 4 stages, per
                             metric and task), subjects improved
  table3_contrasts.md        both - decision, both - command, learned - both
  table4_r02.md              R02 sustained rest, each stage vs raw
  fig_rq2.{png,svg,pdf}      change vs raw (mean, 95 % CI) for the primary metrics,
                             SPARC and R02 false starts, both tasks

Subject = unit (n = 106 per task). Offline twin, real decoder output, no synthetic jitter.

  python3 scripts/rq2_tables.py
"""
import csv
import json
from pathlib import Path

import numpy as np

REPO = Path.home() / 'ur3-sim-jitter-reduction'
TASKS = {'executed': '', 'imagined': '_imagined'}
CONDS = ['raw', 'decision', 'command', 'reduced', 'learned']
NAME = {'raw': 'raw decoder output', 'decision': 'decision filter only', 'command': 'command stage only',
        'reduced': 'both stages (Butterworth + decision filter)', 'learned': 'learned mitigator'}
SHORT = {'decision': 'decision filter', 'command': 'command stage', 'reduced': 'both stages', 'learned': 'learned'}
# metric, label, better direction, format, primary
METRICS = [('correct_pct', 'correct direction %', +1, '{:.1f}', True),
           ('dir_precision', 'direction precision', +1, '{:.3f}', True),
           ('latency_s', 'latency (s)', -1, '{:.2f}', True),
           ('false_starts_per_min', 'false starts / min', -1, '{:.1f}', False),
           ('sparc', 'SPARC', +1, '{:.2f}', False),
           ('reversals_per_min', 'reversals / min', -1, '{:.1f}', False)]
R02 = [('false_starts_per_min', 'false starts / min', -1, '{:.1f}'),
       ('rest_moving_pct', 'moving during rest %', -1, '{:.1f}')]


def boot_ci(v, n=10000, seed=0):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    if len(v) < 2:
        return np.nan, np.nan
    b = np.random.default_rng(seed).choice(v, (n, len(v))).mean(1)
    return tuple(float(x) for x in np.percentile(b, [2.5, 97.5]))


def wilcoxon_p(d):
    from scipy.stats import wilcoxon
    d = np.asarray(d, float); d = d[np.isfinite(d) & (d != 0)]
    return float(wilcoxon(d).pvalue) if len(d) >= 5 else np.nan


def holm(ps):
    ps = np.asarray(ps, float); out = np.full(len(ps), np.nan)
    ok = np.flatnonzero(np.isfinite(ps)); order = ok[np.argsort(ps[ok])]
    run = 0.0
    for i, j in enumerate(order):
        run = max(run, min(1.0, (len(order) - i) * ps[j])); out[j] = run
    return out


def paired(rows, subs, a, b, k):
    d = np.array([rows[s][b][k] - rows[s][a][k] for s in subs
                  if a in rows[s] and b in rows[s] and np.isfinite(rows[s][a][k]) and np.isfinite(rows[s][b][k])])
    lo, hi = boot_ci(d)
    sd = np.std(d, ddof=1) if len(d) > 1 else np.nan
    return dict(n=len(d), mean=float(d.mean()) if len(d) else np.nan, lo=lo, hi=hi,
                dz=float(d.mean() / sd) if sd and sd > 0 else np.nan, p=wilcoxon_p(d), d=d)


def fp(p):
    return '–' if not np.isfinite(p) else ('< 0.001' if p < 0.001 else f'{p:.3f}')


def load(kind, suf):
    f = REPO / 'results' / f'twin_{kind}{suf}' / 'summary.json'
    if not f.exists():
        raise SystemExit(f'{f} missing')
    return json.loads(f.read_text())


def main():
    import warnings
    warnings.filterwarnings('ignore')
    out = REPO / 'results' / 'rq2_paper'
    out.mkdir(parents=True, exist_ok=True)
    data = {t: load('rq2', s) for t, s in TASKS.items()}
    r02 = {t: load('r02', s) for t, s in TASKS.items()}

    # ---- table 1: means
    L1 = ['# Table 1. Closed-loop arm motion per condition (mean [95 % CI] over subjects)', '',
          'Offline twin, held-out test runs, real decoder output (no synthetic jitter), each subject\'s own decoder and '
          'trained stages. Primary metrics: correct direction %, direction precision, latency.', '']
    c1 = []
    for task in TASKS:
        rows, subs = data[task]['per_subject'], data[task]['subjects']
        L1 += [f'## {task} (n = {len(subs)})', '',
               '| condition | ' + ' | '.join(m[1] + (' ★' if m[4] else '') for m in METRICS) + ' |',
               '|---' * (len(METRICS) + 1) + '|']
        for c in CONDS:
            cells = []
            for k, lab, _, f, _ in METRICS:
                v = [rows[s][c][k] for s in subs if c in rows[s]]
                m = np.nanmean(v); lo, hi = boot_ci(v)
                cells.append(f'{f.format(m)} [{f.format(lo)}, {f.format(hi)}]')
                c1.append(dict(task=task, condition=c, metric=k, mean=m, ci_lo=lo, ci_hi=hi, n=len(v)))
            L1.append(f'| {NAME[c]} | ' + ' | '.join(cells) + ' |')
        L1.append('')
    L1.append('★ primary metric.')
    (out / 'table1_means.md').write_text('\n'.join(L1) + '\n')
    with open(out / 'table1_means.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(c1[0])); w.writeheader(); w.writerows(c1)

    # ---- table 2: each stage vs raw
    L2 = ['# Table 2. Each mitigation stage vs raw decoder output (paired over subjects)', '',
          'Mean paired difference (stage − raw) [95 % bootstrap CI], Cohen\'s dz, Wilcoxon signed-rank p, Holm-corrected '
          'p over the four stages (per metric and task), and subjects that changed in the better direction.', '']
    c2, figd = [], {}
    for task in TASKS:
        rows, subs = data[task]['per_subject'], data[task]['subjects']
        L2 += [f'## {task}', '']
        for k, lab, better, f, prim in METRICS:
            res = {c: paired(rows, subs, 'raw', c, k) for c in CONDS[1:]}
            ph = holm([res[c]['p'] for c in CONDS[1:]])
            L2 += [f'**{lab}**' + (' (primary)' if prim else ''), '',
                   '| stage | change vs raw [95 % CI] | dz | p | Holm p | better |', '|---|---|---|---|---|---|']
            for c, h in zip(CONDS[1:], ph):
                r = res[c]
                nb = int(np.sum(np.sign(r['d']) == better))
                g = f.replace('{:', '{:+')
                L2.append(f'| {SHORT[c]} | {g.format(r["mean"])} [{g.format(r["lo"])}, {g.format(r["hi"])}] | {r["dz"]:+.2f} | '
                          f'{fp(r["p"])} | {fp(h)} | {nb}/{r["n"]} |')
                c2.append(dict(task=task, metric=k, stage=c, mean_diff=r['mean'], ci_lo=r['lo'], ci_hi=r['hi'],
                               dz=r['dz'], p=r['p'], p_holm=h, n_better=nb, n=r['n']))
                figd[(task, k, c)] = r
            L2.append('')
    (out / 'table2_vs_raw.md').write_text('\n'.join(L2) + '\n')
    with open(out / 'table2_vs_raw.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(c2[0])); w.writeheader(); w.writerows(c2)

    # ---- table 3: contrasts that isolate each stage
    pairs = [('decision', 'reduced', 'adding the command stage to the decision filter'),
             ('command', 'reduced', 'adding the decision filter to the command stage'),
             ('reduced', 'learned', 'learned mitigator vs both stages')]
    L3 = ['# Table 3. Contrasts that isolate each stage (paired over subjects)', '',
          'Mean paired difference [95 % CI], dz, Wilcoxon p, Holm p over the three contrasts (per metric and task).', '']
    for task in TASKS:
        rows, subs = data[task]['per_subject'], data[task]['subjects']
        L3 += [f'## {task}', '', '| metric | ' + ' | '.join(p[2] for p in pairs) + ' |', '|---' * (len(pairs) + 1) + '|']
        for k, lab, better, f, prim in METRICS:
            res = [paired(rows, subs, a, b, k) for a, b, _ in pairs]
            ph = holm([r['p'] for r in res])
            g = f.replace('{:', '{:+')
            L3.append(f'| {lab} | ' + ' | '.join(
                f'{g.format(r["mean"])} [{g.format(r["lo"])}, {g.format(r["hi"])}], dz {r["dz"]:+.2f}, Holm p {fp(h)}'
                for r, h in zip(res, ph)) + ' |')
        L3.append('')
    (out / 'table3_contrasts.md').write_text('\n'.join(L3) + '\n')

    # ---- table 4: R02
    L4 = ['# Table 4. Sustained rest (R02, eyes closed): false activations', '',
          'R02 was never used in training; every movement is a false activation. Mean [95 % CI] and change vs raw '
          '(Holm over the four stages). Caveat: the decoders\' rest training data is eyes open.', '']
    for task in TASKS:
        rows, subs = r02[task]['per_subject'], r02[task]['subjects']
        dl = r02[task]['decoder_level']
        nonrest = np.mean([dl[s]['nonrest_pct'] for s in subs if s in dl])
        L4 += [f'## {task} decoders (n = {len(subs)}; decoder called non-rest on {nonrest:.1f} % of decisions)', '']
        for k, lab, better, f in R02:
            res = {c: paired(rows, subs, 'raw', c, k) for c in CONDS[1:]}
            ph = holm([res[c]['p'] for c in CONDS[1:]])
            raw = [rows[s]['raw'][k] for s in subs]
            lo, hi = boot_ci(raw)
            L4 += [f'**{lab}** (raw: {f.format(np.mean(raw))} [{f.format(lo)}, {f.format(hi)}])', '',
                   '| stage | mean | change vs raw [95 % CI] | dz | Holm p | better |', '|---|---|---|---|---|---|']
            for c, h in zip(CONDS[1:], ph):
                r = res[c]
                nb = int(np.sum(np.sign(r['d']) == better))
                L4.append(f'| {SHORT[c]} | {f.format(np.mean([rows[s][c][k] for s in subs]))} | '
                          f'{r["mean"]:+.2f} [{r["lo"]:+.2f}, {r["hi"]:+.2f}] | {r["dz"]:+.2f} | {fp(h)} | {nb}/{r["n"]} |')
                if k == 'false_starts_per_min':
                    figd[(task, 'r02', c)] = r
            L4.append('')
    (out / 'table4_r02.md').write_text('\n'.join(L4) + '\n')

    # ---- figure
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
    COL = {'executed': '#257de0', 'imagined': '#f47230'}
    panels = [('correct_pct', 'correct direction %', +1), ('latency_s', 'latency (s)', -1),
              ('false_starts_per_min', 'false starts / min (task runs)', -1), ('r02', 'false starts / min (R02 rest)', -1),
              ('sparc', 'SPARC (smoothness)', +1)]
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': TXT2,
                         'xtick.color': TXT2, 'ytick.color': TXT2, 'axes.labelcolor': TXT})
    fig, axes = plt.subplots(1, len(panels), figsize=(15, 3.9), sharey=True)
    ylab = [SHORT[c] for c in CONDS[1:]]
    for ax, (k, lab, better) in zip(axes, panels):
        for j, task in enumerate(TASKS):
            off = -0.13 if j == 0 else 0.13
            for i, c in enumerate(CONDS[1:]):
                r = figd[(task, k, c)]
                ax.errorbar(r['mean'], i + off, xerr=[[r['mean'] - r['lo']], [r['hi'] - r['mean']]], fmt='o',
                            color=COL[task], ms=5, elinewidth=1.4, capsize=2, zorder=3,
                            label=task if i == 0 else None)
        ax.axvline(0, color=TXT2, lw=0.8, zorder=1)
        ax.set_title(lab, loc='left', fontsize=9.5, color=TXT)
        ax.set_xlabel(f'change vs raw ({"right" if better > 0 else "left"} = better)')
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(axis='x', color=GRID, lw=0.6, zorder=0); ax.tick_params(length=0)
    axes[0].set_yticks(range(len(ylab))); axes[0].set_yticklabels(ylab); axes[0].invert_yaxis()
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=8.5, loc='upper right', ncol=2)
    n = len(data['executed']['subjects'])
    fig.text(0.01, 0.01, f'Mean paired change vs raw decoder output, 95 % bootstrap CI over subjects (n = {n} per task). '
             'Offline twin, held-out runs, real decoder output. R02: eyes-closed baseline, all rest.',
             fontsize=7.5, color=TXT2, ha='left', va='bottom')
    fig.tight_layout(rect=(0, 0.06, 1, 0.93))
    for ext in ('png', 'svg', 'pdf'):
        fig.savefig(out / f'fig_rq2.{ext}', dpi=300 if ext == 'png' else None, facecolor='white')
    plt.close(fig)

    for task in TASKS:
        print(task)
        for k in ('correct_pct', 'latency_s', 'false_starts_per_min', 'sparc'):
            print('  ' + k.ljust(22) + '  '.join(f'{SHORT[c]} {figd[(task, k, c)]["mean"]:+.2f}' for c in CONDS[1:]))
        print('  ' + 'R02 false starts'.ljust(22) + '  '.join(f'{SHORT[c]} {figd[(task, "r02", c)]["mean"]:+.2f}'
                                                         for c in CONDS[1:]))
    print(f'tables + figure -> {out}')


if __name__ == '__main__':
    main()
