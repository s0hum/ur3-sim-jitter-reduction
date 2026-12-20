"""Train the jitter reducer on REAL PhysioNet decoder output, then evaluate it
on the held-out runs the arm replays.

  ros2 run bci_pipeline train_reducer                 # subject 1, models/csp_lda_S001.joblib
  ros2 run bci_pipeline train_reducer --w-jerk 0.2    # weight smoothness more

What it does
  1. Out-of-fold decoder output on the TRAINING runs: each run is cut into
     contiguous blocks; each block is decoded (exactly like the eeg_decoder
     node: causal filter, 2 s window, 4 Hz) by a CSP+LDA fitted on everything
     else minus a guard gap, so no training window overlaps it. This gives
     realistic, never-seen-before decoder probabilities to tune on. The test
     runs are not touched until step 4.
  2. Simulate the whole chain offline at the real rates, using the SAME code
     as the ROS nodes (bci_pipeline.jitter_core):
        decoder -> DecisionFilter -> mapper (50 Hz) -> JitterReducer
     NO synthetic jitter is injected (pipeline v3). The jitter being reduced
     is the real decoder's: wrong classes, class flicker, false activations
     during T0 rest, late onsets - all from PhysioNet EEGMMIDB EEG.
  3. Tune DecisionFilter (alpha, threshold, dwell_k) and JitterReducer
     (gate_s, cutoff_frac) by coordinate search, minimising
        cost = tracking NRMSE
             + w_jerk    * log10(RMS jerk          / same for the raw decoder stream)
             + w_flicker * log10(reversals/min + 1 / same for the raw decoder stream)
     subject to: correct-direction time >= min_correct x the raw decoder's
             AND movement during cues >= min_move x the raw decoder's
     (the second limit stops the search from "winning" by keeping the arm still).
     The reducer cutoff is a fraction of the DECISION Nyquist (2 Hz at 4 Hz
     decisions) and is designed against the COMMAND Nyquist (25 Hz at 50 Hz),
     so the trained value stays valid if either rate changes.
  4. Evaluate on the held-out test runs (decoder trained on all training runs)
     (decoder trained on all training runs): raw decoder / each stage / both.
     The replay is deterministic, so there are no seeds.
     SPARC and LDLJ are reported but never optimised, so they are an honest
     check rather than a target.

Writes models/jitter_reducer_S###.json (read by the launch scripts) and
results/jitter_reducer_S###.md (+ .png if matplotlib is available).
"""
import argparse
import itertools
import json
import time
from pathlib import Path

import joblib
import numpy as np

from bci_pipeline.eeg_common import (CLASSES, DEFAULT_DATA_DIR, DEFAULT_MODEL_DIR,
                                     label_timeline, load_run, make_sos,
                                     stream_decisions)
from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, MIN_CORRECT, MIN_MOVE,
                                      REDUCER_DEFAULTS, feasible, limits_str,
                                      objective_cost, tuning_limits,
                                      DecisionFilter, JitterReducer,
                                      class_to_velocity, evaluate, provenance,
                                      rates_summary)
from bci_pipeline.train_decoder import balance_rest, build_pipeline

SEARCH_DECISION = dict(alpha=[0.2, 0.3, 0.4, 0.5, 0.7, 1.0],
                       threshold=[0.0, 0.3, 0.4, 0.5, 0.6],
                       dwell_k=[1, 2, 3, 4, 6])
SEARCH_REDUCER = dict(gate_s=[0.0, 0.1, 0.2, 0.3, 0.4],
                      cutoff_frac=[0.15, 0.25, 0.35, 0.5, 0.75, 1.0])
CONDITIONS = {                       # name: stages (all on the REAL decoder output)
    'raw decoder (no reduction)': (),
    'decision filter only': ('decision',),
    'command reducer only': ('command',),
    'reduced (both stages)': ('decision', 'command'),
}
METRICS = ['tracking_nrmse', 'rms_jerk', 'sparc', 'ldlj', 'correct_pct', 'wrong_pct',
           'cue_moving_pct', 'dir_precision',
           'rest_moving_pct', 'false_starts_per_min', 'direction_switches_per_min',
           'reversals_per_min', 'latency_s']


# ------------------------------------------------------------- streaming
def make_stream(pipe, cfg, data_dir, subject, run, cmd_hz, decision_hz):
    raw = load_run(data_dir, subject, run)
    sf = raw.info['sfreq']
    x = raw.get_data(picks=cfg['channels'])
    y = label_timeline(raw, run)
    t_dec, probs, truth_dec = stream_decisions(pipe, x, y, cfg, sf, decision_hz)
    t_cmd = np.arange(0, x.shape[1] / sf, 1.0 / cmd_hz)
    truth_cmd = y[np.minimum((t_cmd * sf).astype(int), len(y) - 1)]
    return dict(run=run, t_dec=t_dec, probs=probs, truth_dec=truth_dec,
                t_cmd=t_cmd, truth_cmd=truth_cmd)


def windows_with_ends(data_dir, subject, run, cfg, sos):
    """Training windows of one run + the sample index each window ends at."""
    from bci_pipeline.eeg_common import filter_offline, sliding_windows
    raw = load_run(data_dir, subject, run)
    sf = raw.info['sfreq']
    x = filter_offline(raw.get_data(picks=cfg['channels']), sos)
    y = label_timeline(raw, run)
    X, L, G, E = sliding_windows(x, y, win=int(cfg['win_s'] * sf), step=int(cfg['step_s'] * sf),
                                 settle=int(cfg['settle_s'] * sf), warmup=int(sf),
                                 return_ends=True)
    if run == 1 or run == 2:        # baseline: pseudo-trials, as in train_decoder
        G = G * 1000 + np.arange(len(G)) // max(1, int(4.0 / cfg['step_s']))
    return X, L, G + run * 1_000_000, E, x.shape[1]


def simulate(stream, dec, red, stages, cmd_hz, decision_hz, speed):
    """Offline twin of decoder -> filter -> mapper -> reducer (real decoder output)."""
    n_cls = stream['probs'].shape[1]
    df = DecisionFilter(**dec) if 'decision' in stages else DecisionFilter('none')
    filt = np.array([df.step(p) for p in stream['probs']])
    table = np.stack([class_to_velocity(i, n_cls, speed) for i in range(n_cls)])
    idx = np.searchsorted(stream['t_dec'], stream['t_cmd'], side='right') - 1
    V = np.zeros((len(idx), 6))
    have = idx >= 0
    V[have] = table[np.argmax(filt[idx[have]], axis=1)]
    if 'command' in stages:
        V = JitterReducer(cmd_hz=cmd_hz, decision_hz=decision_hz,
                          **dict(red, speed=speed)).process_block(V)
    return V


def score(streams, dec, red, stages, args, refs=None):
    out = []
    for s in streams:
        V = simulate(s, dec, red, stages, args.cmd_hz, args.decision_hz, args.speed)
        m = evaluate(V, s['truth_cmd'], args.cmd_hz, args.speed, n_classes=len(CLASSES))
        out.append(m)
    agg = {k: float(np.nanmean([m[k] for m in out])) for k in out[0]}
    if refs is not None:
        agg['cost'] = objective_cost(agg, refs, out, args.w_jerk, args.w_flicker)
    return agg


# ---------------------------------------------------------------- search
def grid(space):
    keys = list(space)
    for vals in itertools.product(*[space[k] for k in keys]):
        yield dict(zip(keys, vals))


def search(label, space, fixed, make, streams, refs, limits, args):
    best, best_cost, n_ok = None, np.inf, 0
    fallback = None                     # most correct-direction setting, if none is feasible
    for cand in grid(space):
        dec, red = make(dict(fixed, **cand))
        m = score(streams, dec, red, ('decision', 'command'), args, refs)
        if fallback is None or m['correct_pct'] > fallback[1]['correct_pct']:
            fallback = (cand, m)
        if not feasible(m, limits):
            continue
        n_ok += 1
        if m['cost'] < best_cost:
            best, best_cost, best_m = cand, m['cost'], m
    if best is None:
        # Weak decoders: no setting meets the limits. Don't crash the
        # subject; take the setting that keeps the most correct-direction time.
        best, best_m = fallback
        best_cost = best_m.get('cost', np.nan)
        print(f'  WARNING {label}: no setting met {limits_str(limits)}; '
              f'using the one that keeps the most ({best_m["correct_pct"]:.1f}%)')
    print(f'  {label}: {best}  cost {best_cost:.3f}  (nrmse {best_m["tracking_nrmse"]:.3f}, '
          f'jerk {best_m["rms_jerk"]:.1f}, correct {best_m["correct_pct"]:.1f}%; '
          f'{n_ok} settings feasible)')
    return best


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--model', default=None, help='decoder .joblib (default models/csp_lda_S###.joblib)')
    ap.add_argument('--data-dir', default=str(DEFAULT_DATA_DIR))
    ap.add_argument('--out', default=None, help='reducer params .json')
    ap.add_argument('--results-dir', default=None)
    ap.add_argument('--decision-hz', type=float, default=DECISION_HZ)
    ap.add_argument('--cmd-hz', type=float, default=CMD_HZ)
    ap.add_argument('--speed', type=float, default=0.3, help='rad/s, same as command_mapper')
    ap.add_argument('--w-jerk', type=float, default=0.15,
                    help='weight of log10 jerk ratio vs tracking error (default 0.15)')
    ap.add_argument('--w-flicker', type=float, default=0.15,
                    help='weight of log10 direction-reversal ratio (decoder flicker)')
    ap.add_argument('--blocks', type=int, default=4,
                    help='contiguous blocks per run for out-of-fold decoding')
    ap.add_argument('--min-move', type=float, default=MIN_MOVE,
                    help='keep >= this x the raw decoder\'s movement during cues')
    ap.add_argument('--min-correct', type=float, default=MIN_CORRECT,
                    help='keep >= this fraction of the raw decoder\'s correct-direction time')
    args = ap.parse_args()

    import mne
    mne.set_log_level('ERROR')
    t0 = time.time()
    root = Path(args.data_dir).expanduser().parent
    model_path = Path(args.model or DEFAULT_MODEL_DIR / f'csp_lda_S{args.subject:03d}.joblib')
    out = Path(args.out or model_path.parent / f'jitter_reducer_S{args.subject:03d}.json')
    res_dir = Path(args.results_dir or root / 'results')
    model = joblib.load(model_path)
    pipe, cfg = model['pipeline'], model['config']
    train_runs, test_runs = list(cfg['train_runs']), list(cfg['test_runs'])
    rates = rates_summary(args.decision_hz, args.cmd_hz, cfg['sfreq'])
    print(f'S{args.subject:03d}  decoder {model_path.name}  train runs {train_runs}  '
          f'test runs {test_runs}')
    print(f'rates: EEG {rates["eeg_hz"]:.0f} Hz (Nyquist {rates["eeg_nyquist"]:.0f}) | '
          f'decisions {args.decision_hz:g} Hz (Nyquist {rates["decision_nyquist"]:g}) | '
          f'commands {args.cmd_hz:g} Hz (Nyquist {rates["cmd_nyquist"]:g})')
    print('jitter source: REAL decoder output on PhysioNet EEG (no synthetic injection)')

    # 1. out-of-fold decoder streams on the training runs ------------------
    print(f'\n[1] blocked {args.blocks}-fold out-of-fold decoder output on training runs')
    sos = make_sos(cfg['sfreq'], cfg['band'], cfg['notch'])
    sf = cfg['sfreq']
    win = int(cfg['win_s'] * sf)
    cache = {r: windows_with_ends(args.data_dir, args.subject, r, cfg, sos) for r in train_runs}
    rng = np.random.default_rng(0)
    n_csp = pipe.named_steps['csp'].n_components
    val_streams = []
    for r in train_runs:
        n_samp = cache[r][4]
        edges = np.linspace(0, n_samp, args.blocks + 1).astype(int)
        s = None
        for a, b in zip(edges[:-1], edges[1:]):
            # drop every training window that overlaps the windows the
            # held-out block will be decoded from ([a - win, b)) plus a guard
            parts = []
            for q in train_runs:
                X, L, G, E, _ = cache[q]
                keep = np.ones(len(L), bool) if q != r else \
                    (E <= a - win - win) | (E - win >= b + win)
                parts.append((X[keep], L[keep], G[keep]))
            X, L, G = (np.concatenate([p_[i] for p_ in parts]) for i in range(3))
            X, L, G = balance_rest(X, L, G, rng)
            fold = build_pipeline(n_csp).fit(X, L)
            fs_ = make_stream(fold, cfg, args.data_dir, args.subject, r, args.cmd_hz,
                              args.decision_hz)
            if s is None:
                s = fs_
            blk = (np.round(fs_['t_dec'] * sf) > a) & (np.round(fs_['t_dec'] * sf) <= b)
            s['probs'][blk] = fs_['probs'][blk]
        acc = np.mean(np.argmax(s['probs'], 1) == s['truth_dec'])
        print(f'  R{r:02d}: decision accuracy {acc:.2f} (each block decoded by a model '
              f'that never saw it)')
        val_streams.append(s)
    # references for the cost: the raw (unfiltered) real decoder stream
    refs = []
    for s in val_streams:
        V = simulate(s, {}, {}, (), args.cmd_hz, args.decision_hz, args.speed)
        refs.append(evaluate(V, s['truth_cmd'], args.cmd_hz, args.speed))
    raw = score(val_streams, {}, {}, (), args)
    limits = tuning_limits(raw, args.min_correct, args.min_move)
    print(f'  raw decoder on validation: correct-direction {raw["correct_pct"]:.1f}%, moving '
          f'{raw["cue_moving_pct"]:.1f}% of cue time -> constraint {limits_str(limits)}')

    # 2-3. coordinate search ------------------------------------------------
    print('\n[2] tuning (coordinate search, decision stage <-> command stage)')
    dec = dict(mode='full', alpha=0.3, vote_n=5, threshold=0.5, dwell_k=3)
    red = {k: REDUCER_DEFAULTS[k] for k in ('gate_s', 'cutoff_frac', 'order', 'deadband')}
    for it in range(2):
        dec = dict(dec, **search(f'pass {it + 1} decision filter', SEARCH_DECISION, {},
                                 lambda p: (dict(dec, **p), red), val_streams,
                                 refs, limits, args))
        red = dict(red, **search(f'pass {it + 1} command reducer', SEARCH_REDUCER, {},
                                 lambda p: (dec, dict(red, **p)), val_streams,
                                 refs, limits, args))
    train_metrics = score(val_streams, dec, red, ('decision', 'command'), args, refs)
    reducer = JitterReducer(cmd_hz=args.cmd_hz, decision_hz=args.decision_hz,
                            **dict(red, speed=args.speed))
    print(f'  reducer: {reducer.describe()}')

    # 4. held-out evaluation ----------------------------------------------
    print(f'\n[3] held-out evaluation on runs {test_runs} '
          f'(real decoder output, decoder trained on all training runs)')
    test_streams = [make_stream(pipe, cfg, args.data_dir, args.subject, r, args.cmd_hz,
                                args.decision_hz) for r in test_runs]
    for s in test_streams:
        print(f'  R{s["run"]:02d}: decision accuracy '
              f'{np.mean(np.argmax(s["probs"], 1) == s["truth_dec"]):.2f}')
    results = {}
    for name, stages in CONDITIONS.items():
        per_run = [score([s], dec, red, stages, args) for s in test_streams]
        results[name] = {m: dict(mean=float(np.nanmean([p[m] for p in per_run])),
                                 sd=float(np.nanstd([p[m] for p in per_run])))
                         for m in METRICS}
    print_table(results)

    params = dict(
        **provenance(),
        subject=args.subject, decoder_model=model_path.name, classes=CLASSES,
        trained_on=dict(dataset='PhysioNet EEGMMIDB v1.0.0', train_runs=train_runs,
                        validation='blocked out-of-fold decoder output on train runs (4 blocks/run, guard gap)',
                        test_runs=test_runs, task=cfg.get('task')),
        rates=rates,
        decision_filter=dec,
        reducer=dict(red, speed=args.speed, cutoff_hz=reducer.cutoff_hz, wn=reducer.wn,
                     note='cutoff_frac is a fraction of the decision Nyquist; wn is '
                          'cutoff_hz / command Nyquist'),
        objective=dict(w_jerk=args.w_jerk, w_flicker=args.w_flicker,
                       min_correct=args.min_correct, min_move=args.min_move, blocks=args.blocks,
                       validation_metrics=train_metrics),
        heldout_eval=results,
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(params, indent=2))
    print(f'\nsaved reducer params -> {out}')
    write_report(res_dir, params, test_streams, dec, red, args)
    print(f'done in {time.time() - t0:.0f} s')


def print_table(results):
    cols = [('tracking_nrmse', 'NRMSE', '{:.3f}'), ('rms_jerk', 'jerk', '{:.0f}'),
            ('sparc', 'SPARC', '{:.2f}'), ('ldlj', 'LDLJ', '{:.1f}'),
            ('correct_pct', 'correct%', '{:.1f}'), ('wrong_pct', 'wrong%', '{:.1f}'),
            ('false_starts_per_min', 'FS/min', '{:.1f}'),
            ('reversals_per_min', 'rev/min', '{:.1f}'), ('latency_s', 'lat s', '{:.2f}')]
    print(f'  {"condition":<30}' + ''.join(f'{c[1]:>10}' for c in cols))
    for name, r in results.items():
        print(f'  {name:<30}' + ''.join(f'{c[2].format(r[c[0]]["mean"]):>10}' for c in cols))


def write_report(res_dir, params, test_streams, dec, red, args):
    res_dir.mkdir(parents=True, exist_ok=True)
    s = params['subject']
    r = params['rates']
    rd = params['reducer']
    lines = [
        f'# Jitter reducer - S{s:03d} (PhysioNet EEGMMIDB, real EEG)', '',
        f'Decoder: `{params["decoder_model"]}` (5-class CSP+LDA). Reducer trained on '
        f'blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs {params["trained_on"]["train_runs"]}; '
        f'evaluated on held-out runs {params["trained_on"]["test_runs"]} with '
        'the real decoder output (mean ± sd across the held-out runs). No synthetic jitter '
        'is injected anywhere: the jitter is the decoder\'s own errors on real EEG.', '',
        '## Rates and Nyquist', '',
        '| stream | rate | Nyquist |', '|---|---|---|',
        f'| EEG | {r["eeg_hz"]:g} Hz | {r["eeg_nyquist"]:g} Hz |',
        f'| decisions | {r["decision_hz"]:g} Hz | {r["decision_nyquist"]:g} Hz |',
        f'| commands | {r["cmd_hz"]:g} Hz | {r["cmd_nyquist"]:g} Hz |', '',
        f'Reducer low-pass: {rd["cutoff_frac"]:g} × '
        f'decision Nyquist = {rd["cutoff_hz"]:.2f} Hz (Wn = {rd["wn"]:.3f} of the command Nyquist).', '',
        '## Trained parameters', '',
        f'- decision filter: `{json.dumps(params["decision_filter"])}`',
        f'- command reducer: gate {rd["gate_s"]:g} s, Butterworth order {rd["order"]} at '
        f'{rd["cutoff_hz"]:.2f} Hz',
        f'- jitter source: `{params["jitter_source"]}` (synthetic jitter: no)', '',
        '## Held-out results', '',
        '| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | '
        'wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |',
        '|---|---|---|---|---|---|---|---|---|---|']
    fm = dict(tracking_nrmse='{:.3f}', rms_jerk='{:.0f}', sparc='{:.2f}', ldlj='{:.1f}',
              correct_pct='{:.1f}', wrong_pct='{:.1f}', false_starts_per_min='{:.1f}',
              reversals_per_min='{:.1f}', latency_s='{:.2f}')
    for name, res in params['heldout_eval'].items():
        cells = []
        for k, f in fm.items():
            m, sd = res[k]['mean'], res[k]['sd']
            cells.append(f.format(m) + (f' ± {f.format(sd)}' if sd > 0 else ''))
        lines.append(f'| {name} | ' + ' | '.join(cells) + ' |')
    lines += ['', 'Metrics are computed on the commanded joint velocities (what the controller '
              'receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they '
              'were not optimised. Single subject, simulation only: these numbers describe this '
              'pipeline on S001, not BCI users in general.']
    md = res_dir / f'jitter_reducer_S{s:03d}.md'
    try:
        png = plot_example(res_dir, s, test_streams[0], dec, red, args)
        lines += ['', f'![example]({png.name})']
    except ImportError:
        pass
    md.write_text('\n'.join(lines) + '\n')
    print(f'report -> {md}')


def plot_example(res_dir, subject, stream, dec, red, args):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    V_j = simulate(stream, dec, red, (), args.cmd_hz, args.decision_hz, args.speed)
    V_r = simulate(stream, dec, red, ('decision', 'command'),
                   args.cmd_hz, args.decision_hz, args.speed)
    ideal = np.stack([class_to_velocity(int(c), len(CLASSES), args.speed) for c in stream['truth_cmd']])
    t = stream['t_cmd']
    sel = (t >= 10) & (t < 70)
    fig, axes = plt.subplots(2, 1, figsize=(11, 5.5), sharex=True)
    for ax, j, name in zip(axes, (0, 1), ('shoulder pan (left / right)', 'shoulder lift (fists / feet)')):
        ax.plot(t[sel], ideal[sel, j], color='#9a9a9a', lw=2.2, label='cue (ideal)')
        ax.plot(t[sel], V_j[sel, j], color='#d1495b', lw=0.8, alpha=0.85, label='raw decoder')
        ax.plot(t[sel], V_r[sel, j], color='#2e6fbb', lw=1.6, label='reduced')
        ax.set_ylabel('rad/s')
        ax.set_title(name, loc='left', fontsize=10)
        ax.spines[['top', 'right']].set_visible(False)
        ax.grid(axis='y', color='#e6e6e6', lw=0.6)
    axes[0].legend(loc='lower right', bbox_to_anchor=(1.0, 1.0), ncol=3, frameon=False, fontsize=9)
    axes[1].set_xlabel(f'time in R{stream["run"]:02d} (s)')
    fig.suptitle(f'S{subject:03d} held-out run R{stream["run"]:02d}: commanded joint velocity',
                 x=0.01, ha='left', fontsize=11)
    fig.tight_layout()
    png = res_dir / f'jitter_reducer_S{subject:03d}.png'
    fig.savefig(png, dpi=130)
    plt.close(fig)
    return png


if __name__ == '__main__':
    main()
