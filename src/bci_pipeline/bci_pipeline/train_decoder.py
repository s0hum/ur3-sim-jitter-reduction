"""Train a 5-class (left / right / fists / feet / rest) CSP + LDA decoder
on PhysioNet EEGMMIDB.

--task picks which runs are used (subject 1 shown):
  real      train R03 R05 R07 R09 + R01   test R11 R13   (default: executed movement)
  imagined  train R04 R06 R08 R10 + R01   test R12 R14   (motor imagery)
  both      train R03-R10 + R01           test R11-R14

The test runs are never used for training. They are what eeg_decoder replays
to drive the UR3, so the arm only ever sees EEG the decoder hasn't seen.

  ros2 run bci_pipeline train_decoder                       # --task real
  ros2 run bci_pipeline train_decoder --task imagined
  ros2 run bci_pipeline train_decoder --train-runs 3 7 --test-runs 11 --win 1.5

Windows are cut exactly the way the live node sees data: causal 8-30 Hz
band-pass + 60 Hz notch, then sliding windows of --win seconds.
"""
import argparse
from pathlib import Path

import joblib
import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import (balanced_accuracy_score, classification_report,
                             confusion_matrix)
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.pipeline import Pipeline

from bci_pipeline.eeg_common import (BASELINE_RUNS, CLASSES, DEFAULT_DATA_DIR,
                                     DEFAULT_MODEL_DIR, FF_IMAG_RUNS,
                                     FF_REAL_RUNS, LR_IMAG_RUNS, LR_REAL_RUNS,
                                     MOTOR_CHANNELS, REST, filter_offline,
                                     label_timeline, load_run, make_sos,
                                     run_kind, sliding_windows)


def default_split(task):
    """(train_runs, test_runs): last run of each task type is held out."""
    if task == 'real':
        lr, ff = LR_REAL_RUNS, FF_REAL_RUNS
    elif task == 'imagined':
        lr, ff = LR_IMAG_RUNS, FF_IMAG_RUNS
    else:  # both
        lr, ff = LR_REAL_RUNS + LR_IMAG_RUNS, FF_REAL_RUNS + FF_IMAG_RUNS
    test = sorted([r for r in lr if r >= 11] + [r for r in ff if r >= 11])
    train = sorted(r for r in lr + ff if r not in test) + [1]
    return train, test


def build_pipeline(n_csp):
    from mne.decoding import CSP
    return Pipeline([
        ('csp', CSP(n_components=n_csp, reg='ledoit_wolf', log=True)),
        ('lda', LinearDiscriminantAnalysis(solver='lsqr', shrinkage='auto')),
    ])


def windows_for_run(data_dir, subject, run, cfg, sos):
    raw = load_run(data_dir, subject, run)
    sf = raw.info['sfreq']
    x = raw.get_data(picks=cfg['channels'])
    y = label_timeline(raw, run)
    x = filter_offline(x, sos)
    X, L, G = sliding_windows(
        x, y,
        win=int(cfg['win_s'] * sf),
        step=int(cfg['step_s'] * sf),
        settle=int(cfg['settle_s'] * sf),
        warmup=int(1.0 * sf))
    if run in BASELINE_RUNS:
        # one long rest segment: split into ~4 s pseudo-trials so grouped CV
        # doesn't put overlapping windows in both train and test folds
        G = G * 1000 + np.arange(len(G)) // max(1, int(4.0 / cfg['step_s']))
    return X, L, G + run * 1_000_000


def load_runs(runs, args, cfg, sos):
    parts = [windows_for_run(args.data_dir, args.subject, r, cfg, sos) for r in runs]
    return tuple(np.concatenate([p[i] for p in parts]) for i in range(3))


def balance_rest(X, L, G, rng):
    """Subsample rest windows so rest ≈ the average movement-class count."""
    moving = [np.sum(L == c) for c in range(len(CLASSES)) if c != REST and np.any(L == c)]
    n_keep = int(np.mean(moving)) if moving else 0
    rest = np.flatnonzero(L == REST)
    if len(rest) <= n_keep:
        return X, L, G
    keep = np.sort(np.r_[np.flatnonzero(L != REST), rng.choice(rest, n_keep, replace=False)])
    return X[keep], L[keep], G[keep]


def counts(L):
    return '  '.join(f'{c}={np.sum(L == i)}' for i, c in enumerate(CLASSES))


def report(title, y_true, y_pred):
    labels = list(range(len(CLASSES)))
    present = np.unique(y_true)
    print(f'\n== {title} ==')
    print(f'balanced accuracy: {balanced_accuracy_score(y_true, y_pred):.3f}'
          f'   (chance = {1 / len(present):.3f} for {len(present)} classes)')
    print('confusion matrix (rows = true, cols = predicted):', CLASSES)
    print(confusion_matrix(y_true, y_pred, labels=labels))
    print(classification_report(y_true, y_pred, labels=labels,
                                target_names=CLASSES, digits=3, zero_division=0))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subject', type=int, default=1)
    ap.add_argument('--task', choices=['real', 'imagined', 'both'], default='real')
    ap.add_argument('--train-runs', type=int, nargs='+', default=None,
                    help='override the --task split')
    ap.add_argument('--test-runs', type=int, nargs='+', default=None,
                    help='override the --task split')
    ap.add_argument('--win', type=float, default=2.0, help='window length (s)')
    ap.add_argument('--step', type=float, default=0.25, help='window hop (s)')
    ap.add_argument('--settle', type=float, default=0.5,
                    help='skip this long after each cue (s)')
    ap.add_argument('--csp', type=int, default=8, help='CSP components')
    ap.add_argument('--data-dir', default=str(DEFAULT_DATA_DIR))
    ap.add_argument('--out', default=None, help='model path (.joblib)')
    args = ap.parse_args()

    import mne
    mne.set_log_level('WARNING')

    train_runs, test_runs = default_split(args.task)
    train_runs = args.train_runs or train_runs
    test_runs = args.test_runs or test_runs
    overlap = set(train_runs) & set(test_runs)
    if overlap:
        print(f'WARNING: runs {sorted(overlap)} are in both train and test')

    cfg = dict(channels=MOTOR_CHANNELS, win_s=args.win, step_s=args.step,
               settle_s=args.settle, band=(8.0, 30.0), notch=60.0,
               sfreq=160.0, classes=CLASSES, subject=args.subject, task=args.task,
               train_runs=train_runs, test_runs=test_runs)
    sos = make_sos(cfg['sfreq'], cfg['band'], cfg['notch'])
    rng = np.random.default_rng(0)

    print(f'S{args.subject:03d}  task={args.task}')
    for r in sorted(set(train_runs + test_runs)):
        role = 'train' if r in train_runs else 'TEST '
        print(f'  {role} R{r:02d}  {"  ".join(run_kind(r))}')

    X, L, G = load_runs(train_runs, args, cfg, sos)
    X, L, G = balance_rest(X, L, G, rng)
    print(f'\ntrain windows: {len(L)}   {counts(L)}')

    pipe = build_pipeline(args.csp)
    report('5-fold grouped CV on training runs',
           L, cross_val_predict(pipe, X, L, groups=G, cv=GroupKFold(n_splits=5)))

    pipe.fit(X, L)

    if test_runs:
        Xt, Lt, _ = load_runs(test_runs, args, cfg, sos)
        print(f'\ntest windows: {len(Lt)}   {counts(Lt)}')
        report(f'held-out runs {test_runs} (what the arm will replay)',
               Lt, pipe.predict(Xt))

    out = Path(args.out or DEFAULT_MODEL_DIR / f'csp_lda_S{args.subject:03d}.joblib')
    out.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({'pipeline': pipe, 'config': cfg}, out)
    print(f'\nsaved model -> {out}')


if __name__ == '__main__':
    main()
