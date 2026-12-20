"""ROS-free core of the LEARNED jitter mitigator (Phase 6).

Shared by the live node (jitter_mitigator) and the trainer (train_mitigator),
so the arm in Gazebo and the offline training run the same code - the same
rule jitter_core follows for the hand-designed reducer.

What it is
----------
A second decoder that sits where the Butterworth reducer sits:

  eeg_decoder --/bci/probs-----------------+
       |                                    v
  command_mapper --/bci/cmd_clean--> jitter_mitigator --> UR3

Every 50 Hz command tick it builds a causal feature vector from
  * the decoder's probabilities (latest decision + EMAs at 0.5/1/2/4 s), and
  * the mapper's command stream (trailing means over 0.1-2 s, how often each
    of the 4 directions was dominant over 0.5/1/2 s, short-window spread).
Both come from the real decoder on PhysioNet EEG; nothing is injected.
A multinomial logistic regression trained on logs from the simulated arm
maps those features to the intended class (left/right/fists/feet/rest).
The output stage turns class probabilities into joint velocities
(soft = probability-weighted, or hard = argmax with a confidence threshold)
and low-passes them with a causal Butterworth whose cutoff is a fraction of
the DECISION Nyquist, like jitter_core.JitterReducer.

Everything here is plain numpy/scipy (no sklearn at run time): the trained
model is a JSON of standardisation + weights, so the node does not depend on
the training machine's scikit-learn version.
"""
import json
from collections import deque
from pathlib import Path

import numpy as np
from scipy import signal

from bci_pipeline.jitter_core import (CMD_HZ, DECISION_HZ, DRIVEN, LIFT, PAN,
                                      check_rates, class_to_velocity, nyquist)

N_CLASSES = 5
REST = N_CLASSES - 1
# dominant-direction codes on the command stream, same convention as
# jitter_core._dir_of: +-1 pan, +-2 lift. Class order matches MAP_5.
DIR_CODES = (+1, -1, -2, +2)          # left, right, fists (lift -), feet (lift +)

FEATURE_DEFAULTS = dict(
    cmd_windows_s=[0.1, 0.25, 0.5, 1.0, 2.0],   # trailing mean of pan / lift command
    dir_windows_s=[0.5, 1.0, 2.0],              # fraction of time each direction dominated
    spread_window_s=0.5,                        # std of pan / lift (decoder flicker energy)
    prob_taus_s=[0.5, 1.0, 2.0, 4.0],           # EMA time constants of the decoder probs
    use_probs=True,
    use_cmd=True,
    deadband=0.5,                               # |v| < deadband*speed counts as still
    speed=0.3,
)

OUTPUT_DEFAULTS = dict(
    mode='soft',          # soft: v = speed * sum_c p_c dir_c ; hard: argmax with threshold
    threshold=0.0,        # hard mode: below this max-prob of a movement class -> rest
    cutoff_frac=0.5,      # low-pass cutoff as a fraction of the DECISION Nyquist
    order=2,
    speed=0.3,
)


# ---------------------------------------------------------------- features
class FeatureStream:
    """Streaming, causal feature extractor. step() once per command message."""

    def __init__(self, cmd_hz=CMD_HZ, **params):
        p = dict(FEATURE_DEFAULTS)
        p.update({k: v for k, v in params.items() if v is not None and k in FEATURE_DEFAULTS})
        if not (p['use_probs'] or p['use_cmd']):
            raise ValueError('need at least one of use_probs / use_cmd')
        self.p = p
        self.cmd_hz = float(cmd_hz)
        self.dt = 1.0 / self.cmd_hz
        self.n_cmd = [max(1, int(round(w * self.cmd_hz))) for w in p['cmd_windows_s']]
        self.n_dir = [max(1, int(round(w * self.cmd_hz))) for w in p['dir_windows_s']]
        self.n_spread = max(2, int(round(p['spread_window_s'] * self.cmd_hz)))
        self.n_buf = max(self.n_cmd + self.n_dir + [self.n_spread])
        self.alphas = [1.0 - np.exp(-self.dt / float(t)) for t in p['prob_taus_s']]
        self.reset()

    def reset(self):
        self.buf = np.zeros((self.n_buf, 2))        # pan, lift commands (oldest first)
        self.dirs = np.zeros(self.n_buf, dtype=int)  # dominant-direction codes
        self.p_last = np.eye(N_CLASSES)[REST]
        self.emas = [self.p_last.copy() for _ in self.alphas]

    def names(self):
        out = []
        if self.p['use_probs']:
            out += [f'p_last_{c}' for c in range(N_CLASSES)]
            for t in self.p['prob_taus_s']:
                out += [f'p_ema{t:g}s_{c}' for c in range(N_CLASSES)]
        if self.p['use_cmd']:
            for w in self.p['cmd_windows_s']:
                out += [f'pan_mean{w:g}s', f'lift_mean{w:g}s']
            for w in self.p['dir_windows_s']:
                out += [f'dir{d:+d}_frac{w:g}s' for d in DIR_CODES]
            out += ['pan_std', 'lift_std']
        return out

    def _dir_code(self, pan, lift):
        a = (abs(pan), abs(lift))
        k = 0 if a[0] >= a[1] else 1
        if a[k] < self.p['deadband'] * self.p['speed']:
            return 0
        return (k + 1) * (1 if (pan, lift)[k] > 0 else -1)

    def step(self, cmd, probs=None):
        """cmd: 6 joint velocities (the mapper's command). probs: latest
        decoder probabilities if a NEW decision arrived since the last
        command, else None (the last one is held, as the node does)."""
        if probs is not None:
            self.p_last = np.asarray(probs, dtype=float)
        for i, a in enumerate(self.alphas):          # EMAs advance every command tick
            self.emas[i] = a * self.p_last + (1 - a) * self.emas[i]
        pan, lift = float(cmd[PAN]), float(cmd[LIFT])
        self.buf = np.roll(self.buf, -1, axis=0)
        self.buf[-1] = (pan, lift)
        self.dirs = np.roll(self.dirs, -1)
        self.dirs[-1] = self._dir_code(pan, lift)

        f = []
        if self.p['use_probs']:
            f.append(self.p_last)
            f.extend(self.emas)
        if self.p['use_cmd']:
            s = self.p['speed']
            for n in self.n_cmd:
                f.append(self.buf[-n:].mean(axis=0) / s)
            for n in self.n_dir:
                d = self.dirs[-n:]
                f.append(np.array([np.mean(d == c) for c in DIR_CODES]))
            f.append(self.buf[-self.n_spread:].std(axis=0) / s)
        return np.concatenate(f)


def replay_features(cmd, new_probs, cmd_hz=CMD_HZ, **feat_params):
    """Run FeatureStream over a whole logged session.

    cmd: (n, 6) command messages in arrival order; new_probs: list of length n
    with a probability vector where a decision arrived before that command,
    else None."""
    fs = FeatureStream(cmd_hz=cmd_hz, **feat_params)
    return np.stack([fs.step(c, p) for c, p in zip(cmd, new_probs)])


# ------------------------------------------------------------------- model
class LinearSoftmax:
    """Standardise -> multinomial logistic regression, stored as JSON."""

    def __init__(self, mean, scale, coef, intercept, classes):
        self.mean = np.asarray(mean, float)
        self.scale = np.asarray(scale, float)
        self.coef = np.asarray(coef, float)            # (n_classes_seen, n_features)
        self.intercept = np.asarray(intercept, float)
        self.classes = np.asarray(classes, int)

    @classmethod
    def from_sklearn(cls, pipe):
        sc, lr = pipe.named_steps['scale'], pipe.named_steps['lr']
        return cls(sc.mean_, sc.scale_, lr.coef_, lr.intercept_, lr.classes_)

    def to_dict(self):
        return dict(mean=self.mean.tolist(), scale=self.scale.tolist(),
                    coef=self.coef.tolist(), intercept=self.intercept.tolist(),
                    classes=self.classes.tolist())

    def predict_proba(self, X):
        X = np.atleast_2d(X)
        z = ((X - self.mean) / self.scale) @ self.coef.T + self.intercept
        z -= z.max(axis=1, keepdims=True)
        e = np.exp(z)
        p = e / e.sum(axis=1, keepdims=True)
        full = np.zeros((len(X), N_CLASSES))
        full[:, self.classes] = p
        return full


# ------------------------------------------------------------ output stage
class OutputStage:
    """Class probabilities -> 6 joint velocities, causal low-pass."""

    def __init__(self, cmd_hz=CMD_HZ, decision_hz=DECISION_HZ, **params):
        p = dict(OUTPUT_DEFAULTS)
        p.update({k: v for k, v in params.items() if v is not None and k in OUTPUT_DEFAULTS})
        self.p = p
        self.cmd_hz, self.decision_hz = float(cmd_hz), float(decision_hz)
        self.cutoff_hz = float(p['cutoff_frac']) * nyquist(self.decision_hz)
        check_rates(self.decision_hz, self.cmd_hz, cutoff_hz=self.cutoff_hz)
        self.wn = self.cutoff_hz / nyquist(self.cmd_hz)
        self.sos = signal.butter(int(p['order']), self.wn, btype='low', output='sos')
        self.table = np.stack([class_to_velocity(i, N_CLASSES, p['speed'])
                               for i in range(N_CLASSES)])
        self.reset()

    def reset(self):
        self.zi = np.zeros((self.sos.shape[0], len(DRIVEN), 2))

    def raw(self, P):
        P = np.atleast_2d(P)
        if self.p['mode'] == 'soft':
            return P @ self.table
        k = np.argmax(P, axis=1)
        k = np.where(P[np.arange(len(P)), k] < self.p['threshold'], REST, k)
        return self.table[k]

    def process_block(self, P):
        V = self.raw(P)
        Y, self.zi = signal.sosfilt(self.sos, V[:, list(DRIVEN)].T, axis=1, zi=self.zi)
        out = np.zeros_like(V)
        out[:, list(DRIVEN)] = Y.T
        return out

    def step(self, p):
        return self.process_block(np.asarray(p, float)[None])[0]

    def describe(self):
        extra = f', threshold {self.p["threshold"]:g}' if self.p['mode'] == 'hard' else ''
        return (f'{self.p["mode"]} output{extra}, low-pass order {int(self.p["order"])} at '
                f'{self.cutoff_hz:.2f} Hz = {self.p["cutoff_frac"]:g} x decision Nyquist '
                f'(Wn = {self.wn:.3f})')


# ------------------------------------------------------------ whole thing
class Mitigator:
    """Feature stream + model + output stage, loaded from the trained JSON."""

    def __init__(self, params, cmd_hz=None, decision_hz=None):
        rates = params.get('rates', {})
        self.cmd_hz = float(cmd_hz or rates.get('cmd_hz', CMD_HZ))
        self.decision_hz = float(decision_hz or rates.get('decision_hz', DECISION_HZ))
        self.features = FeatureStream(cmd_hz=self.cmd_hz, **params['features'])
        self.model = LinearSoftmax(**params['model'])
        self.output = OutputStage(cmd_hz=self.cmd_hz, decision_hz=self.decision_hz,
                                  **params['output'])
        if len(self.features.names()) != self.model.mean.size:
            raise ValueError('feature definition does not match the trained model')

    @classmethod
    def load(cls, path, **kw):
        return cls(json.loads(Path(path).expanduser().read_text()), **kw)

    def reset(self):
        self.features.reset()
        self.output.reset()

    def step(self, cmd, probs=None):
        x = self.features.step(cmd, probs)
        p = self.model.predict_proba(x)[0]
        return self.output.step(p), p


# ------------------------------------------------- arm response (sys-id)
def fit_arm_response(cmd, vel, fs, max_delay_s=0.3, taus_s=None):
    """Fit joint velocity = first-order lag (tau) of the command, delayed by d
    samples, from logged sim data. Returns dict(delay_s, tau_s, r2).

    cmd, vel: (n,) aligned at fs. Grid search (it is 2 parameters)."""
    cmd, vel = np.asarray(cmd, float), np.asarray(vel, float)
    taus_s = taus_s or [0.0, 0.01, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3]
    best = (np.inf, 0, 0.0)
    var = np.var(vel) * len(vel)
    for d in range(int(round(max_delay_s * fs)) + 1):
        c = np.r_[np.zeros(d), cmd[:len(cmd) - d]]
        for tau in taus_s:
            y = first_order(c, tau, fs)
            sse = float(np.sum((y - vel) ** 2))
            if sse < best[0]:
                best = (sse, d, tau)
    sse, d, tau = best
    return dict(delay_s=d / fs, tau_s=tau, r2=float(1 - sse / var) if var > 0 else np.nan)


def first_order(x, tau, fs):
    if tau <= 0:
        return np.asarray(x, float).copy()
    a = np.exp(-1.0 / (tau * fs))
    return signal.lfilter([1 - a], [1, -a], np.asarray(x, float))


def arm_response(V, arm, fs):
    """Predicted joint velocity for a (n, 6) command block given a fitted arm."""
    d = int(round(arm.get('delay_s', 0.0) * fs))
    out = np.zeros_like(V)
    for j in DRIVEN:
        c = np.r_[np.zeros(d), V[:len(V) - d, j]] if d else V[:, j]
        out[:, j] = first_order(c, arm.get('tau_s', 0.0), fs)
    return out
