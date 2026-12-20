#!/usr/bin/env python3
"""RQ3: do motion metrics see what decision accuracy misses?

Sweeps the decision filter (EMA alpha x confidence threshold x dwell) on every
subject's held-out test runs, offline twin with the Gazebo-fitted arm, decision
filter only (no command stage), real decoder output (no synthetic jitter).
Per subject x setting it records
  decision level  filtered decision accuracy, Cohen's kappa and balanced accuracy
                  (argmax of the filter output vs cue) and filtered switches per minute
  arm level       jitter_core.evaluate on the twin joint velocity (same metrics
                  as evaluate_sim: correct dir %, direction precision, false
                  starts/min, SPARC, LDLJ, latency, ...)
Then it searches pairs of settings whose decision accuracy is statistically
indistinguishable across subjects but whose motion metrics differ (H3).

The decode is done once per run; each setting re-runs only the 50 Hz chain
(same code as sim_twin.run_session, condition "decision"). Check built in: the
subject's own trained decision-filter setting is also simulated and compared
with the logged RQ2 "decision" sessions in runs_twin_rq2*/ (should match).

  python3 scripts/rq3_sweep.py --task executed [--subjects 1 2 3] [--jobs N]
"""
import argparse
import csv
import itertools
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

try:
    import bci_pipeline  # noqa: F401  (installed by colcon; needs the ROS workspace sourced)
except ModuleNotFoundError:
    raise SystemExit('bci_pipeline not found. Run first:\n'
                     '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')

REPO = Path.home() / 'ur3-sim-jitter-reduction'
ALPHAS = (0.2, 0.5, 1.0)          # 1.0 = no smoothing
THRESHOLDS = (0.0, 0.3, 0.5)      # 0 = no confidence gate
DWELLS = (1, 3, 5)                # decisions in a row before switching
ARM = dict(delay_s=0.0, tau_s=0.01)  # Gazebo-fitted arm, same as run_subjects_twin.sh
CMD_HZ, DEC_HZ, SPEED = 50.0, 4.0, 0.3
EXCLUDED = {88, 92, 100}
METRICS = ['correct_pct', 'dir_precision', 'latency_s', 'false_starts_per_min', 'cue_moving_pct',
           'wrong_pct', 'rest_moving_pct', 'tracking_nrmse', 'reversals_per_min', 'sparc', 'ldlj',
           'rms_jerk']


def simulate(t_dec, probs, truth_dec, dfilt):
    """sim_twin.run_session for condition 'decision' (decision filter, no command stage),
    kept in memory. Returns (streams dict, filtered class per decision)."""
    from bci_pipeline.jitter_core import LIFT, PAN, SoftLimiter, class_to_velocity
    from bci_pipeline.sim_twin import HOME
    t_end = t_dec[-1]
    dt = 1.0 / CMD_HZ
    lag_n = int(round(ARM['delay_s'] * CMD_HZ))
    a = np.exp(-dt / ARM['tau_s']) if ARM['tau_s'] > 0 else 0.0
    pos = np.zeros(6)
    pos[PAN], pos[LIFT] = HOME['pan'], HOME['lift']
    vel = np.zeros(6)
    pending = [np.zeros(6)] * lag_n
    lim_map, lim_guard = SoftLimiter(), SoftLimiter()
    t_cmd = np.arange(dt, t_end + 3.0, dt)
    out = {k: [] for k in ('probs_t', 'probs', 'true_label_t', 'true_label', 'cmd_clean_t',
                           'cmd_clean', 'cmd_ctrl_t', 'cmd_ctrl', 'js_t', 'js_pos', 'js_vel')}
    filt_cls = []
    k_dec, target_probs, t_last_dec = 0, np.eye(5)[4], -1.0
    for t in t_cmd:
        while k_dec < len(t_dec) and t_dec[k_dec] <= t:
            p = probs[k_dec]
            out['probs_t'].append(t_dec[k_dec]); out['probs'].append(p)
            out['true_label_t'].append(t_dec[k_dec]); out['true_label'].append(int(truth_dec[k_dec]))
            target_probs = dfilt.step(p)
            filt_cls.append(int(np.argmax(target_probs)))
            t_last_dec = t_dec[k_dec]
            k_dec += 1
        v = class_to_velocity(int(np.argmax(target_probs)), 5, SPEED) \
            if t - t_last_dec <= 1.0 else np.zeros(6)
        lim_map.update(pos)
        lim_guard.update(pos)
        v = lim_map.apply(v)
        out['cmd_clean_t'].append(t); out['cmd_clean'].append(v)
        vc = lim_guard.apply(v)
        out['cmd_ctrl_t'].append(t + 0.001); out['cmd_ctrl'].append(vc)
        pending.append(np.asarray(vc, float))
        c = pending.pop(0)
        vel = a * vel + (1 - a) * c
        pos = pos + vel * dt
        out['js_t'].append(t + 0.002)
        out['js_pos'].append(pos.copy())
        out['js_vel'].append(vel.copy())
    return {k: np.asarray(v) for k, v in out.items()}, np.asarray(filt_cls)


def run_subject(job):
    subj, task, data_dir = job
    import joblib
    import mne
    import warnings
    mne.set_log_level('ERROR')
    warnings.filterwarnings('ignore')   # incl. sklearn 'y_pred contains classes not in y_true' (harmless here)
    np.seterr(all='ignore')
    from bci_pipeline.evaluate_sim import session_metrics
    from bci_pipeline.fold_decoders import decode_run
    from bci_pipeline.jitter_core import DecisionFilter
    from sklearn.metrics import balanced_accuracy_score, cohen_kappa_score
    md = REPO / 'models' / ('' if task == 'executed' else 'imagined')
    s3 = f'S{subj:03d}'
    cfg = joblib.load(md / f'csp_lda_{s3}.joblib')['config']
    trained = json.loads((md / f'jitter_reducer_{s3}.json').read_text())['decision_filter']
    decoded = {r: decode_run(r, subj, data_dir, str(md), DEC_HZ, use_folds=False)
               for r in cfg['test_runs']}
    settings = [dict(mode='full', alpha=a, threshold=th, dwell_k=d, vote_n=5)
                for a, th, d in itertools.product(ALPHAS, THRESHOLDS, DWELLS)]
    settings.append(dict(trained, tag='trained'))
    rows = []
    for st in settings:
        per_run = []
        for r, (t_dec, probs, truth, _) in decoded.items():
            df = DecisionFilter(**{k: v for k, v in st.items() if k != 'tag'})
            s, fc = simulate(t_dec, probs, truth, df)
            meas = session_metrics(s, CMD_HZ, SPEED)['measured']
            tr = np.asarray(truth)[:len(fc)]
            minutes = len(fc) / DEC_HZ / 60.0
            per_run.append(dict({k: float(meas[k]) for k in METRICS},
                                filt_acc=float(np.mean(fc == tr)),
                                filt_kappa=float(cohen_kappa_score(tr, fc)),
                                filt_bal_acc=float(balanced_accuracy_score(tr, fc)),
                                raw_acc=float(np.mean(np.argmax(probs, 1)[:len(fc)] == tr)),
                                filt_switch_per_min=float(np.sum(fc[1:] != fc[:-1]) / minutes)))
        row = {k: float(np.nanmean([x[k] for x in per_run])) for k in per_run[0]}
        row.update(subject=s3, setting=st.get('tag') or f'a{st["alpha"]}_t{st["threshold"]}_d{st["dwell_k"]}',
                   alpha=st['alpha'], threshold=st['threshold'], dwell_k=st['dwell_k'])
        rows.append(row)
    return rows


def compare_with_rq2(rows, task):
    """Max |difference| between the 'trained' sweep row and the logged RQ2 decision sessions."""
    from bci_pipeline.evaluate_sim import session_metrics
    from bci_pipeline.simlog import find_sessions, load_session
    sim_dir = REPO / f'runs_twin_rq2{"" if task == "executed" else "_imagined"}' / 'sim'
    dev = 0.0
    for r in rows:
        if r['setting'] != 'trained':
            continue
        subj = int(r['subject'][1:])
        paths = find_sessions(sim_dir, split='test', condition='decision', subject=subj, source='twin')
        if not paths:
            continue
        vals = [session_metrics(load_session(p)[1], CMD_HZ, SPEED)['measured'] for p in paths]
        for k in ('correct_pct', 'false_starts_per_min'):
            dev = max(dev, abs(np.nanmean([v[k] for v in vals]) - r[k]))
    return dev


def pair_search(rows):
    """Pairs of settings with indistinguishable filtered accuracy but different motion."""
    from scipy.stats import wilcoxon
    subs = sorted({r['subject'] for r in rows})
    by = {}
    for r in rows:
        if r['setting'] != 'trained':
            by.setdefault(r['setting'], {})[r['subject']] = r
    names = sorted(by)
    out = []
    for a, b in itertools.combinations(names, 2):
        common = [s for s in subs if s in by[a] and s in by[b]]
        if len(common) < 10:
            continue

        def diff(k):
            d = np.array([by[b][s][k] - by[a][s][k] for s in common])
            return d[~np.isnan(d)]

        def p(d):
            d = d[d != 0]
            return float(wilcoxon(d).pvalue) if len(d) >= 5 else 1.0
        dacc = diff('filt_acc')
        rec = dict(a=a, b=b, n=len(common), acc_diff_pts=float(100 * np.mean(dacc)), acc_p=p(dacc))
        for k in ('false_starts_per_min', 'sparc', 'correct_pct', 'reversals_per_min'):
            d = diff(k)
            rec[f'{k}_diff'] = float(np.mean(d)) if len(d) else np.nan
            rec[f'{k}_p'] = p(d)
        out.append(rec)
    m = len(out)
    cand = [r for r in out if r['acc_p'] > 0.05 and abs(r['acc_diff_pts']) < 1.0
            and min(r['false_starts_per_min_p'], r['sparc_p']) * m < 0.05]   # Bonferroni over pairs
    cand.sort(key=lambda r: min(r['false_starts_per_min_p'], r['sparc_p']))
    return out, cand


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--task', choices=['executed', 'imagined'], default='executed')
    ap.add_argument('--subjects', type=int, nargs='*', default=None)
    ap.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 2) - 1))
    args = ap.parse_args()
    import warnings
    warnings.filterwarnings('ignore')
    t0 = time.time()
    suf = '' if args.task == 'executed' else '_imagined'
    out_dir = REPO / 'results' / f'twin_rq3{suf}'
    out_dir.mkdir(parents=True, exist_ok=True)
    md = REPO / 'models' / ('' if args.task == 'executed' else 'imagined')
    subs = [s for s in (args.subjects or range(1, 110)) if s not in EXCLUDED
            and (md / f'csp_lda_S{s:03d}.joblib').exists() and (md / f'jitter_reducer_S{s:03d}.json').exists()]
    n_set = len(ALPHAS) * len(THRESHOLDS) * len(DWELLS)
    print(f'RQ3 sweep: task={args.task}, {len(subs)} subjects x {n_set} settings (+ trained), '
          f'{args.jobs} worker(s)')
    rows, failed = [], []
    data_dir = str(REPO / 'data')
    with ProcessPoolExecutor(max_workers=args.jobs) as ex:
        futs = {ex.submit(run_subject, (s, args.task, data_dir)): s for s in subs}
        for i, f in enumerate(futs, 1):
            s = futs[f]
            try:
                rows += f.result()
                print(f'  [{i}/{len(subs)}] S{s:03d} done ({time.time() - t0:.0f} s)', flush=True)
            except Exception as e:                       # one subject must not stop the rest
                failed.append(s)
                print(f'  [{i}/{len(subs)}] S{s:03d} FAILED: {e!r}', flush=True)

    if not rows:
        raise SystemExit('no subject finished. If the error is "No module named bci_pipeline", run first:\n'
                         '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')
    keys = ['subject', 'setting', 'alpha', 'threshold', 'dwell_k', 'raw_acc', 'filt_acc', 'filt_kappa',
            'filt_bal_acc', 'filt_switch_per_min'] + METRICS
    with open(out_dir / 'sweep.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in sorted(rows, key=lambda r: (r['subject'], r['setting'])):
            w.writerow({k: r[k] for k in keys})
    dev = compare_with_rq2(rows, args.task)
    pairs, cand = pair_search(rows)

    names = sorted({r['setting'] for r in rows if r['setting'] != 'trained'})
    L = [f'# RQ3 decision-filter sweep ({args.task} task, offline twin)', '',
         f'{len({r["subject"] for r in rows})} subjects x {len(names)} settings (alpha {ALPHAS} x threshold '
         f'{THRESHOLDS} x dwell {DWELLS}), decision filter only, held-out test runs, real decoder output, '
         'Gazebo-fitted twin arm. Per-subject values are means over the test runs. Full data: `sweep.csv`.', '',
         f'Check: the subject\'s own trained setting reproduces the logged RQ2 "decision" sessions to within '
         f'{dev:.3g} (correct dir % and false starts/min).', '',
         '## Mean across subjects per setting', '',
         '| setting | filtered acc % | switches/min | correct dir % | dir precision | false starts/min | SPARC | latency s |',
         '|---|---|---|---|---|---|---|---|']
    for n in names:
        rs = [r for r in rows if r['setting'] == n]
        mean = lambda k: np.nanmean([r[k] for r in rs])
        L.append(f'| {n} | {100 * mean("filt_acc"):.1f} | {mean("filt_switch_per_min"):.1f} | '
                 f'{mean("correct_pct"):.1f} | {mean("dir_precision"):.2f} | {mean("false_starts_per_min"):.1f} | '
                 f'{mean("sparc"):.2f} | {mean("latency_s"):.2f} |')
    L += ['', '## H3 candidates', '',
          'Pairs of settings whose filtered decision accuracy differs by under 1 point with Wilcoxon p > 0.05 '
          f'across subjects, but whose false starts/min or SPARC differ (Wilcoxon p, Bonferroni over all '
          f'{len(pairs)} pairs, < 0.05). Note: "indistinguishable" here means not detected, not proven equal.', '']
    if cand:
        L += ['| setting A | setting B | acc diff (pts) | acc p | false starts/min diff | p | SPARC diff | p |',
              '|---|---|---|---|---|---|---|---|']
        for r in cand[:25]:
            L.append(f'| {r["a"]} | {r["b"]} | {r["acc_diff_pts"]:+.2f} | {r["acc_p"]:.2f} | '
                     f'{r["false_starts_per_min_diff"]:+.2f} | {r["false_starts_per_min_p"]:.2g} | '
                     f'{r["sparc_diff"]:+.3f} | {r["sparc_p"]:.2g} |')
        L.append(f'\n{len(cand)} candidate pairs in total (all pairs in `pairs.json`).')
    else:
        L.append('No pair met the criteria.')
    if failed:
        L += ['', f'Failed subjects: {failed}']
    L += ['', 'Simulation only (offline twin), healthy subjects, offline replay.']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'pairs.json').write_text(json.dumps(dict(pairs=pairs, candidates=cand), indent=1))
    try:
        import subprocess
        commit = subprocess.run(['git', '-C', str(REPO), 'rev-parse', '--short', 'HEAD'],
                                capture_output=True, text=True).stdout.strip()
        dirty = bool(subprocess.run(['git', '-C', str(REPO), 'status', '--porcelain'],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:
        commit, dirty = 'unknown', False
    (out_dir / 'provenance.json').write_text(json.dumps(dict(
        task=args.task, git_commit=commit + ('+dirty' if dirty else ''), created=time.strftime('%Y-%m-%dT%H:%M:%S'),
        alphas=ALPHAS, thresholds=THRESHOLDS, dwells=DWELLS, arm=ARM, failed=failed,
        check_max_dev_vs_rq2=dev), indent=1))
    print(f'\n{len(subs) - len(failed)}/{len(subs)} subjects. Check vs RQ2 decision sessions: max dev {dev:.3g}')
    print(f'{len(cand)} H3 candidate pairs (of {len(pairs)})')
    print(f'report -> {out_dir / "summary.md"}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
