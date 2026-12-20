"""Evaluate the held-out (test) sessions logged from the simulated arm.

  ros2 run bci_pipeline evaluate_sim            # subject 1, runs/sim test sessions

Two tables:

  A. CLOSED LOOP, measured. Every test session that was actually run in the
     sim, one row per condition (raw = real decoder output, no mitigation /
     reduced = trained Butterworth
     reducer + decision filter / learned = jitter_mitigator). Metrics are
     computed on the arm's MEASURED joint velocity from /joint_states, and,
     for comparison with results/jitter_reducer_S###.md, on the commanded
     velocity the controller received.

  B. OFFLINE REPLAY, ablations. The logged raw test sessions are replayed
     message by message through each stage (command reducer alone, learned
     probs-only / command-only / both) and pushed through the arm response
     identified from the same sessions' /joint_states. Same real decoder
     output for every row, so differences are the stage, nothing else.

No synthetic jitter anywhere (pipeline v3): the jitter is the decoder's own
errors on real PhysioNet EEG. Means ± sd across repeats (each repeat's value
is the mean over the test runs). Writes results/sim_mitigation_S###.{md,json,png} and appends
the job to runs/eval_log.jsonl.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

from bci_pipeline.eeg_common import DEFAULT_MODEL_DIR
from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, DRIVEN, SOFT_LIMITS, JitterReducer,
                                      evaluate, is_real_data_params,
                                      require_real_data_params)
from bci_pipeline.mitigator_core import Mitigator, arm_response, fit_arm_response
from bci_pipeline.simlog import (DEFAULT_RUNS_DIR, aligned, append_jsonl, find_sessions,
                                 git_commit, load_session, message_sequence, zoh)

ORDER = ['raw', 'reduced', 'learned']
LABELS = {'raw': 'raw decoder output (no mitigation)',
          'reduced': 'Butterworth reducer + decision filter (Phase 5)',
          'learned': 'learned mitigator (this phase)'}
METRICS = [('tracking_nrmse', 'NRMSE ↓', '{:.3f}'), ('rms_jerk', 'RMS jerk ↓', '{:.1f}'),
           ('sparc', 'SPARC ↑', '{:.2f}'), ('ldlj', 'LDLJ ↑', '{:.1f}'),
           ('correct_pct', 'correct dir % ↑', '{:.1f}'), ('dir_precision', 'dir precision ↑', '{:.2f}'),
           ('cue_moving_pct', 'moving in cues % ↑', '{:.1f}'), ('wrong_pct', 'wrong dir % ↓', '{:.1f}'),
           ('false_starts_per_min', 'false starts/min ↓', '{:.1f}'),
           ('reversals_per_min', 'reversals/min ↓', '{:.1f}'), ('latency_s', 'latency s ↓', '{:.2f}'),
           ('beyond_limits_pct', 'outside soft limits % ↓', '{:.1f}')]


def window(s, a, fs):
    """Restrict an aligned session to the replayed run (first decision -> last + 1 s)."""
    t0, t1 = s['probs_t'][0], s['probs_t'][-1] + 1.0
    sel = (a['t'] >= t0) & (a['t'] <= t1)
    return {k: (v[sel] if hasattr(v, '__len__') and len(v) == len(a['t']) else v) for k, v in a.items()}


def beyond_limits_pct(pos, tol=0.02):
    """% of samples where pan or lift is past its soft limit by more than tol rad."""
    bad = np.zeros(len(pos), bool)
    for j, (lo, hi) in SOFT_LIMITS.items():
        bad |= (pos[:, j] < lo - tol) | (pos[:, j] > hi + tol)
    return float(100 * bad.mean())


def session_metrics(s, fs, speed):
    a = window(s, aligned(s, fs), fs)
    out = dict(commanded=evaluate(a['cmd_ctrl'], a['truth'], fs, speed))
    for m in out.values():
        m['beyond_limits_pct'] = np.nan
    if 'js_vel' in a:
        out['measured'] = evaluate(a['js_vel'], a['truth'], fs, speed)
        out['measured']['beyond_limits_pct'] = beyond_limits_pct(a['js_pos'])
    return out


def agg(per_seed):
    """per_seed: {seed: [metrics dict per run]} -> {metric: (mean, sd, n_seeds)}."""
    seed_means = [{k: float(np.nanmean([m[k] for m in ms])) for k in ms[0]}
                  for ms in per_seed.values()]
    return {k: (float(np.nanmean([m[k] for m in seed_means])),
                float(np.nanstd([m[k] for m in seed_means])), len(seed_means))
            for k in seed_means[0]}


def fmt_row(name, r):
    cells = []
    for k, _, f in METRICS:
        m, sd, n = r.get(k, (np.nan, 0.0, 0))
        if np.isnan(m):
            cells.append('–')
            continue
        cells.append(f.format(m) + (f' ± {f.format(sd)}' if n > 1 and sd > 0 else ''))
    return f'| {name} | ' + ' | '.join(cells) + ' |'


def header():
    return ['| condition | ' + ' | '.join(h for _, h, _ in METRICS) + ' |',
            '|---' * (len(METRICS) + 1) + '|']


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--runs-dir', default=str(DEFAULT_RUNS_DIR))
    ap.add_argument('--model-dir', default=str(DEFAULT_MODEL_DIR))
    ap.add_argument('--results-dir', default=None)
    ap.add_argument('--source', default=None, help='gazebo | twin (default: whichever is present; '
                                                    'refuses to mix)')
    ap.add_argument('--speed', type=float, default=0.3)
    ap.add_argument('--cmd-hz', type=float, default=CMD_HZ)
    ap.add_argument('--decision-hz', type=float, default=DECISION_HZ)
    args = ap.parse_args()
    np.seterr(over='ignore', divide='ignore', invalid='ignore')
    import warnings
    warnings.filterwarnings('ignore', category=RuntimeWarning)   # nan-means of empty metrics
    t0 = time.time()
    s3 = f'S{args.subject:03d}'
    fs, speed = args.cmd_hz, args.speed
    sim_dir = Path(args.runs_dir) / 'sim'
    paths = find_sessions(sim_dir, split='test', subject=args.subject, source=args.source)
    sessions = [load_session(p) for p in paths]
    sources = {m.get('source') for m, _ in sessions}
    if not sessions:
        raise SystemExit(f'no test sessions in {sim_dir}. Collect: ./scripts/collect_sim_data.sh test')
    if len(sources) > 1:
        raise SystemExit(f'test sessions mix sources {sources}: pass --source gazebo or --source twin')
    source = sources.pop()
    res_dir = Path(args.results_dir or Path(args.model_dir).resolve().parent / 'results')
    res_dir.mkdir(parents=True, exist_ok=True)
    print(f'{s3}: {len(sessions)} test sessions from {source.upper()}')

    # ---- A. closed loop, measured --------------------------------------
    by_cond = {}
    for m, s in sessions:
        sm = session_metrics(s, fs, speed)
        by_cond.setdefault(m['condition'], {}).setdefault(int(m['seed']), []).append((m, sm))
    table_a = {}
    for c in ORDER:
        if c not in by_cond:
            continue
        table_a[c] = {}
        for kind in ('measured', 'commanded'):
            per = {sd: [x[1][kind] for x in v if kind in x[1]] for sd, v in by_cond[c].items()}
            per = {k: v for k, v in per.items() if v}
            if per:
                table_a[c][kind] = agg(per)
    bad = [(m['session_id'], x) for c in by_cond.values() for v in c.values() for m, sm in v
           if 'measured' in sm and (x := sm['measured']['beyond_limits_pct']) > 5]
    for sid, x in bad:
        print(f'  WARNING {sid}: arm outside its soft limits {x:.0f}% of the run')
    for c, d in table_a.items():
        for kind, r in d.items():
            print(f'  A {c:<9} {kind:<9} NRMSE {r["tracking_nrmse"][0]:.3f}  jerk '
                  f'{r["rms_jerk"][0]:8.1f}  correct {r["correct_pct"][0]:5.1f}%  FS/min '
                  f'{r["false_starts_per_min"][0]:5.1f}  rev/min {r["reversals_per_min"][0]:5.1f}  '
                  f'latency {r["latency_s"][0]:.2f}  outside limits {r["beyond_limits_pct"][0]:.1f}%  '
                  f'(seeds {r["tracking_nrmse"][2]})')

    # ---- B. offline replay on the logged raw (real decoder) test sessions --
    table_b, arm = {}, None
    jit = [(m, s) for m, s in sessions if m['condition'] == 'raw']
    if jit:
        c_all, v_all = [], []
        for _, s in jit:
            a = aligned(s, fs)
            if 'js_vel' in a:
                for j in DRIVEN:
                    c_all.append(a['cmd_ctrl'][:, j]); v_all.append(a['js_vel'][:, j])
        arm = fit_arm_response(np.concatenate(c_all), np.concatenate(v_all), fs) if c_all \
            else dict(delay_s=0.0, tau_s=0.0, r2=float('nan'))
        print(f'  arm response on raw test sessions: delay {arm["delay_s"] * 1000:.0f} ms, '
              f'tau {arm["tau_s"] * 1000:.0f} ms, R2 {arm["r2"]:.3f}')
        stages = {'raw decoder output (no mitigation)': None}
        red_path = Path(args.model_dir) / f'jitter_reducer_{s3}.json'
        if red_path.exists():
            rp = json.loads(red_path.read_text())
            require_real_data_params(rp, red_path)
            rp = rp['reducer']
            stages['Butterworth command reducer only'] = ('reducer', rp)
        for suf, name in (('_cmdonly', 'learned: command history only'),
                          ('_probsonly', 'learned: decoder probs only'),
                          ('', 'learned: probs + command (deployed)')):
            p = Path(args.model_dir) / f'jitter_mitigator_{s3}{suf}.json'
            if p.exists():
                if not is_real_data_params(json.loads(p.read_text())):
                    print(f'  skipping {p.name}: trained on synthetic jitter (retrain it)')
                    continue
                stages[name] = ('learned', p)
        for name, st in stages.items():
            per = {}
            for m, s in jit:
                cmd, new, t = message_sequence(s)
                y = zoh(s['true_label_t'], s['true_label'], t, 4).astype(int)
                if st is None:
                    V = cmd
                elif st[0] == 'reducer':
                    V = JitterReducer(cmd_hz=fs, decision_hz=args.decision_hz,
                                      **{k: v for k, v in st[1].items()
                                         if k in ('gate_s', 'cutoff_frac', 'order', 'deadband',
                                                  'speed')}).process_block(cmd)
                else:
                    mit = Mitigator.load(st[1])
                    V = np.stack([mit.step(c, p)[0] for c, p in zip(cmd, new)])
                sel = (t >= s['probs_t'][0]) & (t <= s['probs_t'][-1] + 1.0)
                Vm = arm_response(V, arm, fs)[sel]
                em = evaluate(Vm, y[sel], fs, speed)
                em['beyond_limits_pct'] = np.nan       # no positions in an offline replay
                per.setdefault(int(m['seed']), []).append(em)
            table_b[name] = agg(per)
            r = table_b[name]
            print(f'  B {name:<36} NRMSE {r["tracking_nrmse"][0]:.3f}  jerk {r["rms_jerk"][0]:8.1f}  '
                  f'correct {r["correct_pct"][0]:5.1f}%  FS/min {r["false_starts_per_min"][0]:5.1f}  '
                  f'latency {r["latency_s"][0]:.2f}')

    # ---- report -----------------------------------------------------------
    runs = sorted({int(m['run']) for m, _ in sessions})
    seeds = sorted({int(m['seed']) for m, _ in sessions})
    rtf = [m.get('rtf') for m, _ in sessions if m.get('rtf')]
    mit_meta = {}
    mp = Path(args.model_dir) / f'jitter_mitigator_{s3}.json'
    if mp.exists():
        j = json.loads(mp.read_text())
        mit_meta = dict(source=j.get('source'), runs=j['trained_on']['runs'],
                        seeds=j['trained_on']['seeds'], n_sessions=len(j['trained_on']['sessions']),
                        output=j['output'], cv=j['cv'], arm=j['arm'])
    banner = ('> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not '
              'from Gazebo. They test the code path; do not report these numbers.\n'
              if source == 'twin' else '')
    L = [f'# Sim-in-the-loop jitter mitigation - {s3}', '', banner,
         f'Source: **{source}**. Held-out PhysioNet runs {runs} replayed through the main decoder '
         f'(never trained on them). No synthetic jitter: the jitter is the decoder\'s own output '
         f'on real EEG. Repeats {seeds}; values are mean ± sd across repeats (each = mean over runs). '
         + (f'Real-time factor of the sim: {np.mean(rtf):.2f}. ' if rtf else ''), '']
    if mit_meta:
        o = mit_meta['output']
        L += ['## Learned mitigator', '',
              f'- trained on {mit_meta["n_sessions"]} logged {mit_meta["source"]} sessions '
              f'(training runs {mit_meta["runs"]}, repeats {mit_meta["seeds"]}, real decoder output, each run decoded by '
              'a decoder that never saw it)',
              f'- arm response identified from /joint_states: delay {mit_meta["arm"]["delay_s"] * 1000:.0f} ms, '
              f'tau {mit_meta["arm"]["tau_s"] * 1000:.0f} ms (R² {mit_meta["arm"]["r2"]:.3f})',
              f'- classifier (leave-one-run-out CV): ' + '; '.join(
                  f'{k} bal. acc {v["oof_balanced_acc"]:.3f}' for k, v in mit_meta['cv'].items()),
              f'- output: {o["mode"]}' + (f', threshold {o["threshold"]:g}' if o['mode'] == 'hard' else '')
              + f', low-pass {o["cutoff_hz"]:.2f} Hz ({o["cutoff_frac"]:g} × decision Nyquist)', '']
    L += ['## A. Closed loop in the sim: measured joint velocity (/joint_states)', ''] + header()
    for c in ORDER:
        if c in table_a and 'measured' in table_a[c]:
            L.append(fmt_row(LABELS[c], table_a[c]['measured']))
    L += ['', 'Same sessions, commanded velocity at the controller (comparable to '
          f'`results/jitter_reducer_{s3}.md`):', ''] + header()
    for c in ORDER:
        if c in table_a and 'commanded' in table_a[c]:
            L.append(fmt_row(LABELS[c], table_a[c]['commanded']))
    if table_b:
        L += ['', '## B. Offline replay of the logged raw test sessions (ablations)', '',
              f'Each stage replayed on the identical logged real decoder output, then passed through the arm '
              f'response fitted on these sessions (delay {arm["delay_s"] * 1000:.0f} ms, '
              f'tau {arm["tau_s"] * 1000:.0f} ms, R² {arm["r2"]:.3f}).', ''] + header()
        for name, r in table_b.items():
            L.append(fmt_row(name, r))
    L += ['', 'Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue '
          '(/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); '
          'none of them were optimised except NRMSE, jerk and reversals (training cost). '
          'Single subject, simulation only.']
    try:
        png = plot(res_dir, s3, sessions, fs)
        if png:
            L += ['', f'![example]({png.name})']
    except ImportError:
        pass
    md = res_dir / f'sim_mitigation_{s3}.md'
    md.write_text('\n'.join(L) + '\n')
    js = dict(subject=args.subject, source=source, runs=runs, seeds=seeds,
              closed_loop=table_a, offline_replay=table_b, arm_test=arm,
              sessions=[m['session_id'] for m, _ in sessions], mitigator=mit_meta,
              created=time.strftime('%Y-%m-%dT%H:%M:%S'),
              git_commit=git_commit(Path(args.model_dir).resolve().parent))
    (res_dir / f'sim_mitigation_{s3}.json').write_text(json.dumps(js, indent=1))
    append_jsonl(Path(args.runs_dir) / 'eval_log.jsonl', dict(job='evaluate_sim', **{
        k: v for k, v in js.items() if k != 'sessions'}, n_sessions=len(sessions),
        report=str(md), seconds=round(time.time() - t0, 1)))
    print(f'report -> {md}\nlogged -> {Path(args.runs_dir) / "eval_log.jsonl"}')


def plot(res_dir, s3, sessions, fs):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from bci_pipeline.jitter_core import class_to_velocity
    # one run, one seed, every condition present
    seed = min(int(m['seed']) for m, _ in sessions)
    run = min(int(m['run']) for m, _ in sessions)
    pick = {m['condition']: s for m, s in sessions if int(m['seed']) == seed and int(m['run']) == run}
    if 'raw' not in pick:
        return None
    colors = dict(raw='#d1495b', reduced='#e09f3e', learned='#2e6fbb')
    fig, axes = plt.subplots(2, 1, figsize=(11, 5.8), sharex=True)
    ref = None
    for c in ('raw', 'reduced', 'learned'):
        if c not in pick:
            continue
        s = pick[c]
        a = window(s, aligned(s, fs), fs)
        t = a['t'] - s['probs_t'][0]
        if ref is None:
            ideal = np.stack([class_to_velocity(int(k), 5, 0.3) for k in a['truth']])
            for ax, j in zip(axes, (0, 1)):
                ax.plot(t, ideal[:, j], color='#9a9a9a', lw=2.2, label='cue (ideal)')
            ref = True
        if 'js_vel' not in a:
            continue
        for ax, j in zip(axes, (0, 1)):
            ax.plot(t, a['js_vel'][:, j], color=colors[c], lw=0.9 if c == 'raw' else 1.5,
                    alpha=0.8 if c == 'raw' else 1.0, label=f'{c} (measured)')
    for ax, name in zip(axes, ('shoulder pan (left / right)', 'shoulder lift (fists / feet)')):
        ax.set_xlim(10, 70)
        ax.set_ylabel('rad/s')
        ax.set_title(name, loc='left', fontsize=10)
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(axis='y', color='#e6e6e6', lw=0.6)
    axes[0].legend(loc='lower right', bbox_to_anchor=(1.0, 1.0), ncol=4, frameon=False, fontsize=8.5)
    axes[1].set_xlabel(f'time in R{run:02d} (s), repeat {seed}')
    src = next(iter(sessions))[0].get('source', '')
    fig.suptitle(f'{s3} R{run:02d}: measured joint velocity of the simulated UR3 ({src})',
                 x=0.01, ha='left', fontsize=11)
    fig.tight_layout()
    png = res_dir / f'sim_mitigation_{s3}.png'
    fig.savefig(png, dpi=130)
    plt.close(fig)
    return png


if __name__ == '__main__':
    main()
