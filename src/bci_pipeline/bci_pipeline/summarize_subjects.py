"""Across-subject summary of the twin experiment (subject = unit of replication).

  ros2 run bci_pipeline summarize_subjects --results-dir results/twin_subjects

Reads results/twin_subjects/S###/sim_mitigation_S###.json (closed-loop, measured
joint velocity, from evaluate_sim) and sim_stats_S###.json (compare_stages) for
every subject, writes results/twin_subjects/summary.{md,json,png}:

  - per-subject table: raw decoder / Butterworth (Phase 5) / learned
  - paired learned - Butterworth difference per subject: mean, 95 % bootstrap
    CI over subjects, Wilcoxon signed-rank p, and how many subjects improved
  - the same for the command-only learned model vs the Butterworth reducer on
    identical inputs (offline replay), i.e. the pure jitter-filter comparison

The twin's arm response is the one fitted from the Gazebo logs, and on S001
the twin matched Gazebo on S001 and S002 (see docs/DATA_PROVENANCE.md). Still a
simulation of a simulation: say so when you cite these numbers.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

# Primary metrics first (fixed before the all-subject run, Plan v3 §5): they can't be
# gamed by keeping the arm still. NRMSE is secondary because it rewards a still arm.
KEY = [('correct_pct', 'correct dir %', +1, '{:.1f}'),
       ('dir_precision', 'direction precision', +1, '{:.2f}'),
       ('latency_s', 'latency s', -1, '{:.2f}'),
       ('false_starts_per_min', 'false starts/min', -1, '{:.1f}'),
       ('cue_moving_pct', 'moving during cues %', +1, '{:.1f}'),
       ('wrong_pct', 'wrong dir %', -1, '{:.1f}'),
       ('tracking_nrmse', 'NRMSE', -1, '{:.3f}'),
       ('reversals_per_min', 'reversals/min', -1, '{:.1f}'),
       ('sparc', 'SPARC', +1, '{:.2f}')]
PRIMARY = ('correct_pct', 'dir_precision', 'latency_s')
CONDS = ['raw', 'reduced', 'learned']
OFFLINE = ('Butterworth, re-tuned on the same sim logs', 'learned, command history only')


def boot_ci(d, n=10000, seed=0):
    d = np.asarray(d, float)
    d = d[~np.isnan(d)]
    if len(d) < 2:
        return np.nan, np.nan
    b = np.random.default_rng(seed).choice(d, (n, len(d)), replace=True).mean(1)
    return tuple(float(x) for x in np.percentile(b, [2.5, 97.5]))


def wilcoxon_p(d):
    from scipy.stats import wilcoxon
    d = np.asarray(d, float)
    d = d[~np.isnan(d) & (d != 0)]
    if len(d) < 5:
        return np.nan
    return float(wilcoxon(d).pvalue)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--results-dir', default=str(Path.home() / 'ur3-sim-jitter-reduction' /
                                                 'results' / 'twin_subjects'))
    ap.add_argument('--task', default='executed', help='label for the report (executed / imagined)')
    args = ap.parse_args()
    root = Path(args.results_dir)
    rows = {}
    for d in sorted(root.glob('S[0-9][0-9][0-9]')):
        s3 = d.name
        mj, sj = d / f'sim_mitigation_{s3}.json', d / f'sim_stats_{s3}.json'
        if not mj.exists():
            print(f'  {s3}: no sim_mitigation json, skipped')
            continue
        m = json.loads(mj.read_text())
        r = {c: {k: m['closed_loop'][c]['measured'].get(k, [np.nan])[0] for k, *_ in KEY}
             for c in CONDS if c in m['closed_loop'] and 'measured' in m['closed_loop'][c]}
        if sj.exists():
            st = json.loads(sj.read_text())['fair_offline']
            r['offline'] = {name: {k: st[name].get(k, np.nan) for k, *_ in KEY}
                            for name in OFFLINE if name in st}
        rows[s3] = r
    if not rows:
        raise SystemExit(f'no subjects under {root}')
    subs = sorted(rows)
    print(f'{len(subs)} subjects: {" ".join(subs)}')

    def paired(get_a, get_b):
        out = {}
        for k, label, better, f in KEY:
            d = np.array([get_b(rows[s])[k] - get_a(rows[s])[k] for s in subs
                          if get_a(rows[s]) is not None and get_b(rows[s]) is not None])
            d = d[~np.isnan(d)]
            lo, hi = boot_ci(d)
            out[k] = dict(n=int(len(d)), mean=float(np.mean(d)) if len(d) else np.nan, lo=lo, hi=hi,
                          p=wilcoxon_p(d), n_better=int(np.sum(np.sign(d) == better)))
        # Holm correction across the primary metrics of this comparison
        ps = sorted((out[k]['p'], k) for k in PRIMARY if not np.isnan(out[k]['p']))
        run = 0.0
        for i, (p, k) in enumerate(ps):
            run = max(run, min(1.0, (len(ps) - i) * p))
            out[k]['p_holm'] = run
        return out

    g = lambda c: (lambda r: r.get(c))
    go = lambda n: (lambda r: r.get('offline', {}).get(n))
    comps = {'learned - Butterworth (closed loop, deployed)': paired(g('reduced'), g('learned')),
             'learned - raw (closed loop)': paired(g('raw'), g('learned')),
             'Butterworth - raw (closed loop)': paired(g('raw'), g('reduced')),
             'command-only learned - Butterworth (same input, offline)':
                 paired(go(OFFLINE[0]), go(OFFLINE[1]))}

    L = ['# Across-subject results (offline twin, Gazebo-fitted arm)', '',
         f'{len(subs)} PhysioNet EEGMMIDB subjects ({", ".join(subs)}), {args.task}-movement task, '
         'held-out runs, real decoder output (no synthetic jitter). Each subject has its own decoder, '
         'Butterworth reducer (Phase 5 training) and learned mitigator (trained on that subject\'s '
         'twin training logs). Metrics on the arm\'s joint velocity. **Twin, not Gazebo**: '
         'the twin was checked against Gazebo on the executed task for S001 and S002, with each '
         'simulator training its own mitigator on the same code (cd2cf10). Correct direction, direction '
         'precision and false starts matched closely (within 1.5 points, 0.04 and 1 per min); learned '
         'latency differed most (up to 0.46 s), and jerk and SPARC read lower in the twin. The imagined '
         'task was not checked in Gazebo. Every subject here is simulated offline.', '',
         '**Primary metrics** (fixed in advance): correct-direction %, direction precision (share of '
         'cue-time movement that goes the cued way) and latency. Neither of the first two can be '
         'improved by keeping the arm still. Both mitigators are tuned under the same limits: keep '
         '≥ 80 % of the raw decoder\'s correct-direction time and ≥ 80 % of its movement during cues.', '',
         '## Per subject', '',
         '| subject | ' + ' | '.join(f'{label} R / B / L' for _, label, _, _ in KEY[:6]) + ' |',
         '|---' * (len(KEY[:6]) + 1) + '|']
    for s in subs:
        cells = []
        for k, _, _, f in KEY[:6]:
            cells.append(' / '.join(f.format(rows[s][c][k]) if c in rows[s] else '–' for c in CONDS))
        L.append(f'| {s} | ' + ' | '.join(cells) + ' |')
    L += ['', 'R = raw decoder output, B = Butterworth reducer + decision filter, L = learned mitigator.', '',
          '## Paired differences across subjects', '',
          'Mean of the per-subject difference, 95 % bootstrap CI over subjects, Wilcoxon signed-rank '
          'p (two-sided, needs ≥ 5 subjects), Holm-corrected p over the three primary metrics, and how '
          'many subjects moved in the better direction.', '']
    for comp, d in comps.items():
        L += [f'### {comp}', '', '| metric | mean diff | 95 % CI | Wilcoxon p | Holm p | better in |',
              '|---|---|---|---|---|---|']
        for k, label, better, f in KEY:
            x = d[k]
            p = '–' if np.isnan(x['p']) else f'{x["p"]:.3f}'
            ph = f'{x["p_holm"]:.3f}' if 'p_holm' in x else '–'
            name = f'**{label}**' if k in PRIMARY else label
            L.append(f'| {name} ({"↑" if better > 0 else "↓"}) | {x["mean"]:+.3f} | '
                     f'[{x["lo"]:+.3f}, {x["hi"]:+.3f}] | {p} | {ph} | {x["n_better"]}/{x["n"]} |')
        L.append('')
    L += ['Holm correction covers only the three primary metrics within each comparison; the other '
          'p values are descriptive. Simulation only.']
    (root / 'summary.md').write_text('\n'.join(L) + '\n')
    (root / 'summary.json').write_text(json.dumps(dict(subjects=subs, per_subject=rows,
                                                       paired=comps, created=time.strftime(
                                                           '%Y-%m-%dT%H:%M:%S')), indent=1,
                                                  default=lambda o: None))
    try:
        plot(root, rows, subs)
    except ImportError:
        pass
    for comp, d in comps.items():
        print(f'\n{comp}')
        for k, label, better, f in KEY:
            x = d[k]
            print(f'  {label:<18} {x["mean"]:+8.3f} [{x["lo"]:+8.3f}, {x["hi"]:+8.3f}]  '
                  f'p={x["p"]:.3f}  better {x["n_better"]}/{x["n"]}')
    print(f'\nreport -> {root / "summary.md"}')


def plot(root, rows, subs):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    panels = [('correct_pct', 'correct direction % ↑'), ('dir_precision', 'direction precision ↑'),
              ('latency_s', 'latency s ↓'), ('cue_moving_pct', 'moving during cues % ↑')]
    colors = dict(raw='#d1495b', reduced='#e09f3e', learned='#2e6fbb')
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.6))
    x = np.arange(len(CONDS))
    for ax, (k, title) in zip(axes, panels):
        vals = np.array([[rows[s].get(c, {}).get(k, np.nan) for c in CONDS] for s in subs])
        for v in vals:
            ax.plot(x, v, color='#c8c8c8', lw=0.8, zorder=1)
        for i, c in enumerate(CONDS):
            ax.scatter(np.full(len(subs), i), vals[:, i], color=colors[c], s=16, zorder=2)
            ax.scatter([i], [np.nanmean(vals[:, i])], color='black', marker='_', s=300, zorder=3)
        ax.set_xticks(x, ['raw', 'Butterworth', 'learned'], fontsize=8.5)
        ax.set_title(title, fontsize=10, loc='left')
        ax.spines[['top', 'right']].set_visible(False)
    fig.suptitle(f'{len(subs)} PhysioNet subjects, offline twin with Gazebo-fitted arm '
                 '(lines join one subject; bar = mean)', x=0.01, ha='left', fontsize=10.5)
    fig.tight_layout()
    fig.savefig(root / 'summary.png', dpi=130)
    plt.close(fig)


if __name__ == '__main__':
    main()
