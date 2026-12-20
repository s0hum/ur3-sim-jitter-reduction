"""Blocked out-of-fold CSP+LDA decoders for replaying the TRAINING runs.

To learn a jitter mitigator from the simulated arm, the training sessions must
contain realistic decoder errors. Replaying a training run through the main
decoder (fitted on that very run) would make the decoder look far better than
it is.

Same scheme as train_reducer step 1: each training run is cut into --blocks
contiguous blocks; block k is decoded by a CSP+LDA fitted on every training
window EXCEPT those overlapping that block (plus a one-window guard gap).
Other blocks of the same run stay in training, which avoids the run-to-run
drift confound you get with leave-one-RUN-out (R03 held out -> its left/right
trials mostly decoded as "fists"). The eeg_decoder node switches model at the
block edges (fold_map parameter); sim_twin does the same offline.

  ros2 run bci_pipeline fold_decoders --subject 1
  -> models/folds/csp_lda_S001_R03_b0.joblib ... + models/folds/S001_folds.json
"""
import argparse
import json
import time
from pathlib import Path

import joblib
import numpy as np

from bci_pipeline.eeg_common import (DEFAULT_DATA_DIR, DEFAULT_MODEL_DIR, label_timeline,
                                     load_run, make_sos, stream_decisions)
from bci_pipeline.train_decoder import balance_rest, build_pipeline


def fold_map_path(model_dir, subject):
    return Path(model_dir) / 'folds' / f'S{subject:03d}_folds.json'


def load_fold_map(model_dir, subject):
    p = fold_map_path(model_dir, subject)
    return json.loads(p.read_text()) if p.exists() else None


def blocks_for(fold_map, run):
    """[(start_sample, end_sample, model_path), ...] for a run, or None."""
    if not fold_map or str(run) not in fold_map['folds']:
        return None
    return [(b['start'], b['end'], b['model']) for b in fold_map['folds'][str(run)]]


def block_of(blocks, end_sample):
    """Index of the block a decision ending at end_sample belongs to: (a, b]."""
    for i, (a, b, _) in enumerate(blocks):
        if a < end_sample <= b:
            return i
    return 0 if end_sample <= blocks[0][0] else len(blocks) - 1


def decode_run(run, subject, data_dir, model_dir, decision_hz, use_folds):
    """Offline twin of eeg_decoder for one run: (t_dec, probs, truth, model_desc).
    Uses the block fold models for training runs when use_folds, else the main model."""
    main_path = Path(model_dir) / f'csp_lda_S{subject:03d}.joblib'
    main = joblib.load(main_path)
    cfg = main['config']
    raw = load_run(data_dir, subject, run)
    sf = raw.info['sfreq']
    x = raw.get_data(picks=cfg['channels'])
    y = label_timeline(raw, run)
    blocks = blocks_for(load_fold_map(model_dir, subject), run) if use_folds else None
    if not blocks:
        t, p, tr = stream_decisions(main['pipeline'], x, y, cfg, sf, decision_hz)
        return t, p, tr, str(main_path)
    t = p = tr = None
    ends = None
    for i, (a, b, mp) in enumerate(blocks):
        ti, pi, tri = stream_decisions(joblib.load(mp)['pipeline'], x, y, cfg, sf, decision_hz)
        if t is None:
            t, p, tr = ti, pi.copy(), tri
            ends = np.round(t * sf).astype(int)
        sel = np.array([block_of(blocks, e) == i for e in ends])
        p[sel] = pi[sel]
    return t, p, tr, str(fold_map_path(model_dir, subject))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--model', default=None, help='main decoder (default models/csp_lda_S###.joblib)')
    ap.add_argument('--data-dir', default=str(DEFAULT_DATA_DIR))
    ap.add_argument('--model-dir', default=str(DEFAULT_MODEL_DIR))
    ap.add_argument('--blocks', type=int, default=4)
    args = ap.parse_args()

    import mne
    mne.set_log_level('ERROR')
    from bci_pipeline.train_reducer import windows_with_ends
    model_path = Path(args.model or Path(args.model_dir) / f'csp_lda_S{args.subject:03d}.joblib')
    main_model = joblib.load(model_path)
    cfg = main_model['config']
    n_csp = main_model['pipeline'].named_steps['csp'].n_components
    sos = make_sos(cfg['sfreq'], cfg['band'], cfg['notch'])
    sf = cfg['sfreq']
    win = int(cfg['win_s'] * sf)
    train_runs = list(cfg['train_runs'])
    out_dir = Path(args.model_dir) / 'folds'
    out_dir.mkdir(parents=True, exist_ok=True)
    cache = {r: windows_with_ends(args.data_dir, args.subject, r, cfg, sos) for r in train_runs}
    rng = np.random.default_rng(0)
    folds = {}
    t0 = time.time()
    for r in train_runs:
        n_samp = cache[r][4]
        edges = np.linspace(0, n_samp, args.blocks + 1).astype(int)
        folds[str(r)] = []
        accs = []
        for k, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
            parts = []
            for q in train_runs:
                X, L, G, E, _ = cache[q]
                keep = np.ones(len(L), bool) if q != r else \
                    (E <= a - win - win) | (E - win >= b + win)
                parts.append((X[keep], L[keep], G[keep]))
            X, L, G = (np.concatenate([p_[i] for p_ in parts]) for i in range(3))
            X, L, G = balance_rest(X, L, G, rng)
            pipe = build_pipeline(n_csp).fit(X, L)
            Xr, Lr, _, Er, _ = cache[r]
            inb = (Er > a) & (Er <= b)
            if inb.any():
                accs.append(float(np.mean(pipe.predict(Xr[inb]) == Lr[inb])))
            p = out_dir / f'csp_lda_S{args.subject:03d}_R{r:02d}_b{k}.joblib'
            joblib.dump({'pipeline': pipe,
                         'config': dict(cfg, fold_of=model_path.name, fold_run=r,
                                        fold_block=[int(a), int(b)])}, p)
            folds[str(r)].append(dict(start=int(a), end=int(b), model=str(p.resolve())))
        print(f'  R{r:02d}: {args.blocks} block decoders, window accuracy on their own block '
              f'{np.mean(accs):.2f}')
    fold_map_path(args.model_dir, args.subject).write_text(json.dumps(dict(
        subject=args.subject, main_model=str(model_path.resolve()), blocks=args.blocks,
        guard='training windows overlapping [start - 2*win, end + win) of the block dropped',
        folds=folds, created=time.strftime('%Y-%m-%dT%H:%M:%S')), indent=2))
    print(f'fold map -> {fold_map_path(args.model_dir, args.subject)}  ({time.time() - t0:.0f} s)')


if __name__ == '__main__':
    main()
