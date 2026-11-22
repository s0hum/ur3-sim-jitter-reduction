"""Shared EEG code used by BOTH offline training and the live eeg_decoder node.

Keeping preprocessing in one place guarantees the decoder sees the same
signal online that it was trained on (same channels, same causal filter,
same window length).

PhysioNet EEGMMIDB, per subject: 14 runs, 64 channels, 160 Hz, S###R##.edf
  R01            baseline, eyes open             (all rest)
  R02            baseline, eyes closed           (all rest)
  R03 R07 R11    REAL     open/close LEFT or RIGHT fist   T1 = left,  T2 = right
  R04 R08 R12    IMAGINED open/close LEFT or RIGHT fist   T1 = left,  T2 = right
  R05 R09 R13    REAL     open/close BOTH fists or BOTH feet  T1 = fists, T2 = feet
  R06 R10 R14    IMAGINED open/close BOTH fists or BOTH feet  T1 = fists, T2 = feet
  T0 = rest between cues in every task run.
Subjects 88, 92, 100 have bad annotations/sampling -> excluded.
"""
from pathlib import Path

import numpy as np
from scipy import signal

# Class order used on /bci/probs everywhere. REST is always LAST.
CLASSES = ['left', 'right', 'fists', 'feet', 'rest']
LEFT, RIGHT, FISTS, FEET, REST = 0, 1, 2, 3, 4

ALL_RUNS = list(range(1, 15))
BASELINE_RUNS = [1, 2]
LR_REAL_RUNS = [3, 7, 11]        # executed left/right fist
LR_IMAG_RUNS = [4, 8, 12]        # imagined left/right fist
FF_REAL_RUNS = [5, 9, 13]        # executed both fists / both feet
FF_IMAG_RUNS = [6, 10, 14]       # imagined both fists / both feet
LR_RUNS = LR_REAL_RUNS + LR_IMAG_RUNS
FF_RUNS = FF_REAL_RUNS + FF_IMAG_RUNS
REAL_RUNS = sorted(LR_REAL_RUNS + FF_REAL_RUNS)
IMAG_RUNS = sorted(LR_IMAG_RUNS + FF_IMAG_RUNS)
EXCLUDED_SUBJECTS = {88, 92, 100}
SFREQ = 160.0


def run_kind(run):
    """'baseline' | 'left/right' | 'fists/feet' and 'real' | 'imagined'."""
    if run in BASELINE_RUNS:
        return 'baseline', 'rest'
    return ('left/right' if run in LR_RUNS else 'fists/feet',
            'real' if run in REAL_RUNS else 'imagined')


def event_codes(run):
    """What T0/T1/T2 mean in this run, as class indices."""
    if run in LR_RUNS:
        return {'T0': REST, 'T1': LEFT, 'T2': RIGHT}
    if run in FF_RUNS:
        return {'T0': REST, 'T1': FISTS, 'T2': FEET}
    return {'T0': REST}

# Channels over sensorimotor cortex (first 21 of the PhysioNet montage).
# Hand movement -> mu/beta changes over C3/C4; feet -> over Cz (midline).
MOTOR_CHANNELS = [
    'FC5', 'FC3', 'FC1', 'FCz', 'FC2', 'FC4', 'FC6',
    'C5', 'C3', 'C1', 'Cz', 'C2', 'C4', 'C6',
    'CP5', 'CP3', 'CP1', 'CPz', 'CP2', 'CP4', 'CP6',
]

DEFAULT_DATA_DIR = Path.home() / 'ur3-sim-jitter-reduction' / 'data'
DEFAULT_MODEL_DIR = Path.home() / 'ur3-sim-jitter-reduction' / 'models'


# ----------------------------------------------------------------- loading
def find_edf(data_dir, subject, run):
    """Locate S###R##.edf anywhere under data_dir (MNE nests it deeply)."""
    name = f'S{subject:03d}R{run:02d}.edf'
    hits = sorted(Path(data_dir).expanduser().rglob(name))
    if not hits:
        raise FileNotFoundError(
            f'{name} not found under {data_dir}. Run: ros2 run bci_pipeline download_data')
    return hits[0]


def load_run(data_dir, subject, run):
    """Return an MNE Raw with standard 10-05 channel names (C3, Cz, ...)."""
    import mne
    from mne.datasets import eegbci
    raw = mne.io.read_raw_edf(find_edf(data_dir, subject, run),
                              preload=True, verbose='ERROR')
    eegbci.standardize(raw)              # 'C3..' -> 'C3', 'Fcz.' -> 'FCz'
    return raw


def label_timeline(raw, run):
    """Per-sample ground-truth class index (see CLASSES) for a run."""
    n = raw.n_times
    y = np.full(n, REST, dtype=int)
    if run in BASELINE_RUNS:
        return y
    code = event_codes(run)
    sf = raw.info['sfreq']
    for ann in raw.annotations:
        if ann['description'] not in code:
            continue
        a = int(round(ann['onset'] * sf))
        b = min(n, a + int(round(ann['duration'] * sf)))
        y[a:b] = code[ann['description']]
    return y


def trial_ids(y):
    """Number each contiguous same-label segment (a 'trial') for grouped CV."""
    ids = np.zeros(len(y), dtype=int)
    ids[1:] = np.cumsum(y[1:] != y[:-1])
    return ids


# --------------------------------------------------------------- filtering
def make_sos(sfreq=SFREQ, band=(8.0, 30.0), notch=60.0, order=4):
    """Causal Butterworth band-pass + IIR notch as one SOS cascade."""
    bp = signal.butter(order, band, btype='bandpass', fs=sfreq, output='sos')
    if notch and notch < sfreq / 2:
        b, a = signal.iirnotch(notch, Q=30.0, fs=sfreq)
        bp = np.vstack([bp, signal.tf2sos(b, a)])
    return bp


class CausalFilter:
    """Streaming filter: call .process(chunk) on consecutive (n_ch, n) chunks.

    Output is sample-for-sample identical to running sosfilt over the whole
    recording at once, so training (offline) and replay (online) match.
    """

    def __init__(self, sos, n_channels):
        self.sos = sos
        self.n_channels = n_channels
        self.reset()

    def reset(self):
        self.zi = np.zeros((self.sos.shape[0], self.n_channels, 2))

    def process(self, chunk):
        out, self.zi = signal.sosfilt(self.sos, chunk, axis=1, zi=self.zi)
        return out


def filter_offline(x, sos):
    """Causal filter over a whole (n_ch, n_samples) array (zero initial state)."""
    return CausalFilter(sos, x.shape[0]).process(x)


def stream_decisions(pipe, x_raw, y, cfg, sfreq, rate_hz=4.0):
    """Offline twin of the eeg_decoder node for ONE run.

    Same causal filter, same window, same decision instants (every
    sfreq/rate_hz samples, first real decision once window + 1 s of filter
    settling is available; before that the node publishes 'rest').

    Returns t (s, decision times), probs (n_dec, n_classes), truth (n_dec,).
    """
    n_cls = len(cfg['classes'])
    rest = n_cls - 1
    xf = filter_offline(x_raw, make_sos(sfreq, cfg['band'], cfg['notch']))
    win = int(cfg['win_s'] * sfreq)
    hop = int(round(sfreq / rate_hz))
    ends = np.arange(hop, x_raw.shape[1] + 1, hop)
    probs = np.tile(np.eye(n_cls)[rest], (len(ends), 1))
    ok = ends >= win + int(sfreq)
    if ok.any():
        X = np.stack([xf[:, b - win:b] for b in ends[ok]])
        p = pipe.predict_proba(X)
        full = np.zeros((len(X), n_cls))
        full[:, pipe.classes_] = p
        probs[ok] = full
    return ends / sfreq, probs, y[ends - 1]


# --------------------------------------------------------------- windowing
def sliding_windows(x, y, win, step, settle, warmup, return_ends=False):
    """Cut (n_ch, n) into windows of `win` samples every `step` samples.

    Keeps only windows that lie entirely inside ONE label segment and start
    at least `settle` samples after that segment began (reaction time after
    the cue). Windows inside the first `warmup` samples (filter transient)
    are dropped.

    Returns X (n_win, n_ch, win), labels (n_win,), groups (n_win,)
    [, ends (n_win,) = sample index one past each window, if return_ends].
    """
    tid = trial_ids(y)
    seg_start = np.zeros(len(y), dtype=int)
    starts = np.r_[0, np.flatnonzero(np.diff(tid)) + 1]
    for s, e in zip(starts, np.r_[starts[1:], len(y)]):
        seg_start[s:e] = s

    X, L, G, E = [], [], [], []
    for end in range(max(win, warmup), x.shape[1] + 1, step):
        a = end - win
        if tid[a] != tid[end - 1]:
            continue
        if a - seg_start[a] < settle:
            continue
        X.append(x[:, a:end])
        L.append(y[end - 1])
        G.append(tid[end - 1])
        E.append(end)
    if not X:
        out = (np.empty((0, x.shape[0], win)), np.empty(0, int), np.empty(0, int))
        return out + (np.empty(0, int),) if return_ends else out
    out = (np.stack(X), np.array(L), np.array(G))
    return out + (np.array(E),) if return_ends else out
