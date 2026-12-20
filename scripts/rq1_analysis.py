#!/usr/bin/env python3
"""RQ1: how does real decoder error propagate into arm motion?

One operating point per subject x task (executed, imagined): the subject's own
5-class decoder on its held-out test runs, raw decoder output (no mitigation),
offline twin with the Gazebo-fitted arm. Nothing is re-simulated: the decoder
metrics are computed from the logged raw test sessions in runs_twin*/sim, and
the motion metrics are read from results/twin_subjects*/S###/sim_mitigation_S###.json
(closed loop, measured joint velocity).

x-axis (decoder quality, per point)
  kappa             Cohen's kappa of the 4 Hz decisions vs the cue (PRIMARY x)
  bal_acc           5-class balanced accuracy of the decisions
  acc               plain decision accuracy
  dec_fa_per_min    decoder false activations per minute of rest (T0): onsets of a
                    non-rest decision while the cue is rest
y-axis (arm motion, per point)
  primary   correct_pct, false_starts_per_min, latency_s   (fixed in Plan v3 §5)
  secondary dir_precision, sparc, ldlj

H1: motion quality degrades non-linearly with decoder error; there is a knee.
For each (x, y) it fits, on the pooled points (both tasks):
  - Spearman rho
  - isotonic regression (monotone, direction fixed per metric) for the figure
  - linear fit and a 2-segment hinge fit  y = a + b1*x + b2*max(0, x - k),
    k chosen by least squares over the 10th-90th percentile of x
  - bootstrap over SUBJECTS (both tasks of a subject resampled together, 2000x):
    95 % CI of the knee k and of the slope change b2. A slope change whose CI
    excludes 0 is evidence for a knee (non-linearity); the knee CI says where.
  - delta AIC (hinge - linear); negative favours the hinge (k counted as a parameter)
Per-task fits are reported too. Subject = unit of replication.

Outputs: results/rq1/operating_points.csv, fits.json, summary.md,
         fig_rq1.{png,svg,pdf}

  source /opt/ros/lyrical/setup.bash && source install/setup.bash
  python3 scripts/rq1_analysis.py
"""
import argparse
import csv
import json
import time
from pathlib import Path

import numpy as np

try:
    import bci_pipeline  # noqa: F401
except ModuleNotFoundError:
    raise SystemExit('bci_pipeline not found. Run first:\n'
                     '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')
from bci_pipeline.simlog import find_sessions, load_session

REPO = Path.home() / 'ur3-sim-jitter-reduction'
EXCLUDED = {88, 92, 100}
REST, DEC_HZ = 4, 4.0
TASKS = {'executed': '', 'imagined': '_imagined'}
# metric, label, direction (+1: higher is better motion), primary?
YS = [('correct_pct', 'correct direction %', +1, True),
      ('false_starts_per_min', 'false starts / min', -1, True),
      ('latency_s', 'latency (s)', -1, True),
      ('dir_precision', 'direction precision', +1, False),
      ('sparc', 'SPARC', +1, False),
      ('ldlj', 'LDLJ', +1, False)]
XS = [('kappa', "Cohen's kappa"), ('bal_acc', 'balanced accuracy (5 classes)'),
      ('acc', 'decision accuracy'), ('dec_fa_per_min', 'decoder false activations / min of rest')]
PRIMARY_X = 'kappa'


def decoder_metrics(paths):
    from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score
    preds, truths, fa, rest_n = [], [], 0, 0
    for p in paths:
        _, s = load_session(p)
        pr = np.argmax(np.asarray(s['probs']), 1)
        tr = np.asarray(s['true_label']).astype(int)[:len(pr)]
        pr = pr[:len(tr)]
        preds.append(pr); truths.append(tr)
        rest = tr == REST
        active = pr != REST
        # onset of a non-rest decision while the cue is (and was) rest
        fa += int(np.sum(active[1:] & ~active[:-1] & rest[1:] & rest[:-1]))
        rest_n += int(rest.sum())
    pr, tr = np.concatenate(preds), np.concatenate(truths)
    return dict(acc=float(np.mean(pr == tr)), bal_acc=float(balanced_accuracy_score(tr, pr)),
                kappa=float(cohen_kappa_score(tr, pr)),
                dec_fa_per_min=fa / (rest_n / DEC_HZ / 60.0) if rest_n else np.nan,
                n_decisions=int(len(pr)))


def load_points():
    rows, missing = [], []
    for task, suf in TASKS.items():
        sim_dir = REPO / f'runs_twin{suf}' / 'sim'
        res_dir = REPO / 'results' / f'twin_subjects{suf}'
        for subj in range(1, 110):
            if subj in EXCLUDED:
                continue
            s3 = f'S{subj:03d}'
            mj = res_dir / s3 / f'sim_mitigation_{s3}.json'
            paths = find_sessions(sim_dir, split='test', condition='raw', subject=subj, source='twin')
            if not mj.exists() or not paths:
                missing.append(f'{s3} {task}')
                continue
            meas = json.loads(mj.read_text())['closed_loop']['raw']['measured']
            row = dict(subject=s3, task=task, **decoder_metrics(paths))
            for k, *_ in YS:
                v = meas.get(k, [np.nan])[0]
                row[k] = float(v) if v is not None and np.isfinite(v) else np.nan
            rows.append(row)
    return rows, missing


def hinge_fit(x, y, grid):
    """Least-squares 2-segment hinge; returns (k, a, b1, b2, sse)."""
    best = None
    for k in grid:
        X = np.column_stack([np.ones_like(x), x, np.maximum(0.0, x - k)])
        coef, *_ = np.linalg.lstsq(X, y, rcond=None)
        sse = float(np.sum((X @ coef - y) ** 2))
        if best is None or sse < best[4]:
            best = (float(k), *map(float, coef), sse)
    return best


def linear_fit(x, y):
    X = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return (*map(float, coef), float(np.sum((X @ coef - y) ** 2)))


def aic(sse, n, p):
    return n * np.log(sse / n) + 2 * p


def analyse(rows, xk, yk, n_boot, seed=0):
    from scipy.stats import spearmanr
    pts = [(r['subject'], r[xk], r[yk]) for r in rows if np.isfinite(r[xk]) and np.isfinite(r[yk])]
    if len(pts) < 20:
        return None
    subs = sorted({p[0] for p in pts})
    x = np.array([p[1] for p in pts]); y = np.array([p[2] for p in pts])
    grid = np.quantile(x, np.linspace(0.10, 0.90, 41))
    k, a, b1, b2, sse_h = hinge_fit(x, y, grid)
    a_l, b_l, sse_l = linear_fit(x, y)
    n = len(x)
    rho, p_rho = spearmanr(x, y)
    rng = np.random.default_rng(seed)
    by_sub = {s: [i for i, p in enumerate(pts) if p[0] == s] for s in subs}
    ks, b2s = [np.nan], [np.nan]
    if n_boot:
        ks, b2s = [], []
    for _ in range(n_boot):
        idx = np.concatenate([by_sub[s] for s in rng.choice(subs, len(subs), replace=True)])
        kb, _, _, b2b, _ = hinge_fit(x[idx], y[idx], grid)
        ks.append(kb); b2s.append(b2b)
    return dict(n_points=n, n_subjects=len(subs), spearman_rho=float(rho), spearman_p=float(p_rho),
                linear=dict(intercept=a_l, slope=b_l, sse=sse_l),
                hinge=dict(knee=k, intercept=a, slope_below=b1, slope_change=b2, slope_above=b1 + b2, sse=sse_h),
                knee_ci=[float(v) for v in np.percentile(ks, [2.5, 97.5])],
                slope_change_ci=[float(v) for v in np.percentile(b2s, [2.5, 97.5])],
                delta_aic_hinge_minus_linear=float(aic(sse_h, n, 4) - aic(sse_l, n, 2)),
                x_range=[float(x.min()), float(x.max())])


def figure(rows, fits, out_dir):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from sklearn.isotonic import IsotonicRegression
    TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
    COL = {'executed': '#257de0', 'imagined': '#f47230'}
    prim = [y for y in YS if y[3]]
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': TXT2,
                         'xtick.color': TXT2, 'ytick.color': TXT2, 'axes.labelcolor': TXT})
    fig, axes = plt.subplots(1, len(prim), figsize=(12.5, 4.2))
    for ax, (yk, ylab, direc, _) in zip(axes, prim):
        f = fits['pooled'][PRIMARY_X].get(yk)
        for task in TASKS:
            pts = [(r[PRIMARY_X], r[yk]) for r in rows if r['task'] == task
                   and np.isfinite(r[PRIMARY_X]) and np.isfinite(r[yk])]
            if pts:
                xs, ys = zip(*pts)
                ax.scatter(xs, ys, s=22, color=COL[task], edgecolor='white', linewidth=0.8,
                           alpha=0.9, zorder=3, label=f'{task} (n={len(pts)})')
        pts = [(r[PRIMARY_X], r[yk]) for r in rows if np.isfinite(r[PRIMARY_X]) and np.isfinite(r[yk])]
        xs, ys = map(np.array, zip(*pts))
        o = np.argsort(xs)
        iso = IsotonicRegression(increasing=direc > 0).fit(xs, ys)
        ax.plot(xs[o], iso.predict(xs[o]), color=TXT2, lw=1.2, ls=(0, (4, 2)), zorder=4,
                label='isotonic fit')
        if f:
            h = f['hinge']
            xx = np.linspace(xs.min(), xs.max(), 200)
            ax.plot(xx, h['intercept'] + h['slope_below'] * xx + h['slope_change'] * np.maximum(0, xx - h['knee']),
                    color=TXT, lw=2, zorder=5, label='hinge fit')
            lo, hi = f['knee_ci']
            ax.axvspan(lo, hi, color='#999999', alpha=0.15, lw=0, zorder=1, label='knee 95% CI')
            ax.axvline(h['knee'], color=TXT, lw=0.8, zorder=2)
        ax.axvline(0, color=TXT2, lw=0.6, ls=':', zorder=1)
        ax.set_xlabel("decoder Cohen's kappa (0 = chance)")
        ax.set_title(ylab, loc='left', fontsize=10, color=TXT)
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(color=GRID, lw=0.6, zorder=0)
        ax.tick_params(length=0)
    axes[0].legend(frameon=False, fontsize=7.5, loc='upper left')
    n = len({r['subject'] for r in rows})
    fig.text(0.01, 0.01, f'One point per subject and task: raw decoder output on the held-out test runs, offline twin '
             f'with the Gazebo-fitted arm ({n} PhysioNet EEGMMIDB subjects). Knee CI: bootstrap over subjects.',
             fontsize=7.5, color=TXT2, ha='left', va='bottom')
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    for ext in ('png', 'svg', 'pdf'):
        fig.savefig(out_dir / f'fig_rq1.{ext}', dpi=300 if ext == 'png' else None, facecolor='white')
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--boot', type=int, default=2000, help='bootstrap resamples over subjects')
    args = ap.parse_args()
    import warnings
    warnings.filterwarnings('ignore')
    t0 = time.time()
    out_dir = REPO / 'results' / 'rq1'
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, missing = load_points()
    if not rows:
        raise SystemExit('no operating points found')
    keys = ['subject', 'task', 'acc', 'bal_acc', 'kappa', 'dec_fa_per_min', 'n_decisions'] + [y[0] for y in YS]
    with open(out_dir / 'operating_points.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in keys})
    print(f'{len(rows)} operating points ({len(missing)} missing)')

    fits = {'pooled': {}, 'executed': {}, 'imagined': {}}
    for scope in fits:
        sub = rows if scope == 'pooled' else [r for r in rows if r['task'] == scope]
        for xk, _ in XS:
            fits[scope][xk] = {}
            for yk, *_ in YS:
                if xk == 'dec_fa_per_min' and yk != 'false_starts_per_min':
                    continue                       # decoder false activations are only paired with false starts
                n_boot = args.boot if (xk == PRIMARY_X or scope == 'pooled') else 0
                fits[scope][xk][yk] = analyse(sub, xk, yk, n_boot)
        print(f'  fitted {scope}')
    figure(rows, fits, out_dir)

    def line(scope, xk, yk, lab):
        f = fits[scope][xk].get(yk)
        if not f:
            return f'| {lab} | – | – | – | – | – | – |'
        h = f['hinge']
        kci = f'[{f["knee_ci"][0]:.2f}, {f["knee_ci"][1]:.2f}]' if np.all(np.isfinite(f['knee_ci'])) else '–'
        bci = f'[{f["slope_change_ci"][0]:+.2f}, {f["slope_change_ci"][1]:+.2f}]' if np.all(np.isfinite(f['slope_change_ci'])) else '–'
        return (f'| {lab} | {f["spearman_rho"]:+.2f} (p {f["spearman_p"]:.2g}) | {h["knee"]:.2f} {kci} | '
                f'{h["slope_below"]:+.1f} → {h["slope_above"]:+.1f} | {h["slope_change"]:+.1f} {bci} | '
                f'{f["delta_aic_hinge_minus_linear"]:+.1f} | {f["n_points"]} |')
    head = ['| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | '
            'ΔAIC hinge − linear | points |', '|---|---|---|---|---|---|---|']
    n_sub = len({r['subject'] for r in rows})
    ex = [r for r in rows if r['task'] == 'executed']; im = [r for r in rows if r['task'] == 'imagined']
    rng = lambda rs, k: f'{np.nanmin([r[k] for r in rs]):.2f} to {np.nanmax([r[k] for r in rs]):.2f} (median {np.nanmedian([r[k] for r in rs]):.2f})'
    L = ['# RQ1: decoder error vs arm motion (offline twin)', '',
         f'{len(rows)} operating points: {n_sub} subjects x executed / imagined, raw decoder output on the held-out '
         'test runs, closed loop in the offline twin (Gazebo-fitted arm), measured joint velocity. No synthetic jitter. '
         f'Primary x: Cohen\'s kappa of the 4 Hz decisions. Bootstrap: {args.boot} resamples of subjects (both tasks '
         'of a subject together).', '',
         f'Spread of the x-axis: kappa executed {rng(ex, "kappa")}, imagined {rng(im, "kappa")}; '
         f'balanced accuracy executed {rng(ex, "bal_acc")}, imagined {rng(im, "bal_acc")}.', '',
         '## Pooled (both tasks), x = Cohen\'s kappa', ''] + head
    for yk, lab, _, prim in YS:
        L.append(line('pooled', 'kappa', yk, lab + (' (primary)' if prim else '')))
    L += ['', 'How to read it: a knee is supported when the slope-change CI excludes 0 and ΔAIC is clearly negative '
          '(about −2 or lower). The knee CI says where along the decoder-quality axis it sits. A wide knee CI '
          'means the location is uncertain even if a bend exists.', '',
          '## By task, x = Cohen\'s kappa', '']
    for scope in ('executed', 'imagined'):
        L += [f'### {scope}', ''] + head
        for yk, lab, _, prim in YS:
            L.append(line(scope, 'kappa', yk, lab))
        L.append('')
    L += ['## Robustness: other x-axes (pooled)', '']
    for xk, xlab in XS[1:]:
        L += [f'### x = {xlab}', ''] + head
        for yk, lab, _, prim in YS:
            if yk in fits['pooled'][xk]:
                L.append(line('pooled', xk, yk, lab))
        L.append('')
    if missing:
        L += [f'Missing operating points ({len(missing)}): {", ".join(missing[:30])}' + (' ...' if len(missing) > 30 else ''), '']
    L += ['Figure: `fig_rq1.png`. Data: `operating_points.csv`. All fits: `fits.json`.',
          'Simulation only (offline twin), healthy subjects, offline replay, 5-class decoders (see the confound check).']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    try:
        import subprocess
        commit = subprocess.run(['git', '-C', str(REPO), 'rev-parse', '--short', 'HEAD'], capture_output=True,
                                text=True).stdout.strip()
        dirty = bool(subprocess.run(['git', '-C', str(REPO), 'status', '--porcelain'], capture_output=True,
                                    text=True).stdout.strip())
    except Exception:
        commit, dirty = 'unknown', False
    (out_dir / 'fits.json').write_text(json.dumps(dict(fits=fits, missing=missing, boot=args.boot,
                                                       git_commit=commit + ('+dirty' if dirty else ''),
                                                       created=time.strftime('%Y-%m-%dT%H:%M:%S')), indent=1))
    for yk, lab, _, prim in YS:
        if not prim:
            continue
        f = fits['pooled']['kappa'][yk]
        print(f'  {lab:<22} rho {f["spearman_rho"]:+.2f}  knee {f["hinge"]["knee"]:.2f} '
              f'[{f["knee_ci"][0]:.2f}, {f["knee_ci"][1]:.2f}]  slope change {f["hinge"]["slope_change"]:+.1f} '
              f'[{f["slope_change_ci"][0]:+.1f}, {f["slope_change_ci"][1]:+.1f}]  dAIC {f["delta_aic_hinge_minus_linear"]:+.1f}')
    print(f'report -> {out_dir / "summary.md"}  figure -> {out_dir / "fig_rq1.png"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
