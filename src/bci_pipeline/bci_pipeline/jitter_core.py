"""ROS-free jitter logic shared by the live nodes AND the offline trainer.

Everything that touches a signal lives here, so the arm in Gazebo and the
offline training/evaluation run literally the same code:

  DecisionFilter   decision-level smoothing / idle gate (jitter_filter node)
  map_probs        probabilities -> 6 joint velocities (command_mapper node)
  JitterReducer    command-level gate + low-pass       (jitter_reducer node)
  metrics          SPARC, LDLJ, jerk, false starts, latency (offline only)

The jitter is REAL: it is what the CSP+LDA decoder does on PhysioNet EEGMMIDB
EEG (misclassifications, flicker between classes, false activations during
T0 rest, late onsets). Nothing synthetic is injected (pipeline v3).

Sampling rates and Nyquist
--------------------------
There are three streams, each with its own Nyquist frequency (fs / 2):

  stream          rate (fs)    Nyquist   what lives there
  EEG             160 Hz       80 Hz     8-30 Hz band-pass, 60 Hz notch
  decisions         4 Hz        2 Hz     decoder output -> intended motion
  commands         50 Hz       25 Hz     joint velocities

The rule that keeps the pipeline consistent when any rate changes:

  The decoder can only change its mind 4 times a second, so the user's
     intended motion contains nothing above the DECISION Nyquist (2 Hz).
     Anything above that in the command stream is staircase edges or jitter.
     The reducer's low-pass cutoff is therefore stored as a fraction of the
     decision Nyquist (cutoff_frac), and the Butterworth is designed against
     the COMMAND Nyquist:  Wn = cutoff_frac * (f_dec / 2) / (f_cmd / 2).
     Change either rate and the cutoff follows automatically.
"""
from collections import Counter, deque

import numpy as np
from scipy import signal

# ------------------------------------------------------------------ rates
EEG_HZ = 160.0          # PhysioNet EEGMMIDB sampling rate
DECISION_HZ = 4.0       # eeg_decoder output rate
CMD_HZ = 50.0           # command_mapper publishing rate


def nyquist(fs):
    return float(fs) / 2.0


def check_rates(decision_hz=DECISION_HZ, cmd_hz=CMD_HZ, cutoff_hz=None):
    """Raise ValueError if a filter cutoff doesn't fit the streams it lives in."""
    if cmd_hz <= decision_hz:
        raise ValueError(f'command rate {cmd_hz} Hz must exceed decision rate {decision_hz} Hz')
    if cutoff_hz is not None:
        if not 0 < cutoff_hz < nyquist(cmd_hz):
            raise ValueError(f'cutoff {cutoff_hz} Hz must be in (0, {nyquist(cmd_hz)}) Hz')
        if cutoff_hz > nyquist(decision_hz) + 1e-9:
            raise ValueError(
                f'cutoff {cutoff_hz} Hz is above the decision Nyquist {nyquist(decision_hz)} Hz: '
                'it would pass content the decoder cannot have produced')


def rates_summary(decision_hz=DECISION_HZ, cmd_hz=CMD_HZ, eeg_hz=EEG_HZ):
    return dict(eeg_hz=eeg_hz, decision_hz=decision_hz, cmd_hz=cmd_hz,
                eeg_nyquist=nyquist(eeg_hz), decision_nyquist=nyquist(decision_hz),
                cmd_nyquist=nyquist(cmd_hz))


# --------------------------------------------------- probs -> velocities
JOINTS = ['shoulder_pan_joint', 'shoulder_lift_joint', 'elbow_joint',
          'wrist_1_joint', 'wrist_2_joint', 'wrist_3_joint']
PAN, LIFT = 0, 1
DRIVEN = (PAN, LIFT)
# class index -> (joint index, direction). Rest is always the last class.
MAP_3 = {0: (PAN, +1), 1: (PAN, -1)}                                  # left, right, rest
MAP_5 = {0: (PAN, +1), 1: (PAN, -1), 2: (LIFT, -1), 3: (LIFT, +1)}    # left, right, fists, feet, rest


# Soft position limits (rad) for the driven joints, same values as command_mapper.
# Lift: the UR sim starts upright at -1.57.
SOFT_LIMITS = {PAN: (-3.0, 3.0), LIFT: (-2.4, -0.8)}


def apply_soft_limits(v, pos, limits=None):
    """Zero any driven-joint velocity that would push a joint further past its
    soft limit (moving back inside is always allowed). pos: 6 joint positions
    in JOINTS order, or None (unknown -> no limiting)."""
    v = np.array(v, dtype=float)
    if pos is None:
        return v
    for j, (lo, hi) in (limits or SOFT_LIMITS).items():
        if (pos[j] >= hi and v[j] > 0) or (pos[j] <= lo and v[j] < 0):
            v[j] = 0.0
    return v


class SoftLimiter:
    """Soft limits WITH hysteresis. A joint that reaches a limit is latched:
    motion further out is blocked until the joint is back inside by `release`
    rad. Without the latch, a joint parked exactly on the limit flickers across
    it (sensor noise), and the command toggles on/off many times a second -
    that chatter shows up as false starts and jerk.

    update(pos) on every /joint_states; apply(v) on every command."""

    def __init__(self, limits=None, release=0.05):
        self.limits = dict(limits or SOFT_LIMITS)
        self.release = float(release)
        self.held = {}              # joint -> +1 (held at hi) / -1 (held at lo)
        self.pos = None

    def update(self, pos):
        self.pos = pos
        for j, (lo, hi) in self.limits.items():
            q = pos[j]
            if q >= hi:
                self.held[j] = +1
            elif q <= lo:
                self.held[j] = -1
            elif (self.held.get(j) == +1 and q < hi - self.release) or \
                    (self.held.get(j) == -1 and q > lo + self.release):
                del self.held[j]

    def blocks(self, j, vj):
        h = self.held.get(j)
        return (h == +1 and vj > 0) or (h == -1 and vj < 0)

    def apply(self, v):
        v = np.array(v, dtype=float)
        for j in self.held:
            if self.blocks(j, v[j]):
                v[j] = 0.0
        return v


def class_to_velocity(i, n_classes, speed):
    mapping = MAP_5 if n_classes == 5 else MAP_3
    v = np.zeros(6)
    if i in mapping:
        j, s = mapping[i]
        v[j] = s * speed
    return v


def map_probs(p, speed):
    """Top class -> 6 joint velocities (what command_mapper sends)."""
    p = list(p)
    return class_to_velocity(max(range(len(p)), key=lambda k: p[k]), len(p), speed)


# ------------------------------------------------- decision-level filter
def _one_hot(i, n):
    return [1.0 if k == i else 0.0 for k in range(n)]


def _argmax(v):
    return max(range(len(v)), key=lambda k: v[k])


class DecisionFilter:
    """Smooths decoder probabilities before they reach the mapper.

    mode:
      none  - pass through (baseline)
      ema   - exponential moving average of probabilities
      vote  - majority vote over the last vote_n decisions
      full  - EMA + confidence threshold (below -> rest) + dwell
              (a class must win dwell_k decisions in a row before the arm switches)
    alpha / vote_n / dwell_k are in DECISIONS, so they scale with decision_hz.
    """

    MODES = ('none', 'ema', 'vote', 'full')

    def __init__(self, mode='full', alpha=0.3, vote_n=5, threshold=0.5, dwell_k=3):
        if mode not in self.MODES:
            raise ValueError(f'mode must be one of {self.MODES}')
        self.mode, self.alpha, self.vote_n = mode, float(alpha), int(vote_n)
        self.threshold, self.dwell_k = float(threshold), int(dwell_k)
        self.reset()

    def reset(self):
        self.ema = None
        self.history = deque(maxlen=self.vote_n)
        self.decided = self.candidate = None
        self.count = 0

    def step(self, p):
        p = [float(x) for x in p]
        n = len(p)
        rest = n - 1
        if self.decided is None:
            self.decided = self.candidate = rest
        a = self.alpha
        self.ema = p if self.ema is None else [a * x + (1 - a) * y for x, y in zip(p, self.ema)]

        if self.mode == 'none':
            return p
        if self.mode == 'ema':
            return list(self.ema)
        if self.mode == 'vote':
            self.history.append(_argmax(p))
            return _one_hot(Counter(self.history).most_common(1)[0][0], n)
        i = _argmax(self.ema)                                   # full
        if self.ema[i] < self.threshold:
            i = rest
        if i == self.candidate:
            self.count += 1
        else:
            self.candidate, self.count = i, 1
        if self.count >= self.dwell_k:
            self.decided = self.candidate
        return _one_hot(self.decided, n)


# ------------------------------------------------------- data provenance
# Since pipeline v3 there is NO synthetic jitter anywhere in training or
# evaluation: the only jitter is what the real CSP+LDA decoder produces on
# PhysioNet EEGMMIDB EEG (wrong classes, class flicker, false activations
# during T0 rest, late onsets). Every trained params file carries this tag,
# and the nodes / scripts refuse files without it (they were trained on the
# old injected Gaussian / tremor / spurious / dropped-command jitter).
JITTER_SOURCE = 'real_decoder_output'
DATASET = 'PhysioNet EEGMMIDB v1.0.0'


def provenance():
    return dict(jitter_source=JITTER_SOURCE, synthetic_jitter=False, dataset=DATASET)


def is_real_data_params(params):
    """True if a trained params dict was fit on real decoder output only."""
    return (params.get('jitter_source') == JITTER_SOURCE
            and params.get('synthetic_jitter') is False
            and not any(float(v or 0) for k, v in params.get('injection', {}).items()
                        if k not in ('seed', 'speed')))


def require_real_data_params(params, path=''):
    if not is_real_data_params(params):
        raise RuntimeError(
            f'{path or "params"} was trained with SYNTHETIC injected jitter (pre-v3). '
            'Retrain on real EEGMMIDB decoder output: ./scripts/train_jitter_reducer.sh '
            '(reducer) and ./scripts/run_phase6.sh (learned mitigator).')


# -------------------------------------------------------- jitter reducer
REDUCER_DEFAULTS = dict(
    gate_s=0.2,          # a new direction must persist this long (s) before it passes
    cutoff_frac=0.5,     # low-pass cutoff as a fraction of the DECISION Nyquist
    order=2,             # Butterworth order
    deadband=0.5,        # |v| below deadband*speed counts as "rest"
    speed=0.3,           # rad/s, nominal command speed (same as command_mapper)
)


class JitterReducer:
    """Command-level jitter reducer, sits between command_mapper and the controller.

      1. direction gate - the dominant (joint, sign) must persist gate_s seconds
         before it is accepted; until then the last accepted command is held.
         Removes one-decision false activations and class flicker shorter
         than gate_s.
      2. causal Butterworth low-pass at cutoff_frac x decision Nyquist
         (see module docstring) - rounds off the 4 Hz decision staircase.
    """

    def __init__(self, cmd_hz=CMD_HZ, decision_hz=DECISION_HZ, joints=DRIVEN, **params):
        p = dict(REDUCER_DEFAULTS)
        p.update({k: v for k, v in params.items() if v is not None})
        self.p = p
        self.cmd_hz, self.decision_hz = float(cmd_hz), float(decision_hz)
        self.joints = list(joints)
        self.cutoff_hz = float(p['cutoff_frac']) * nyquist(self.decision_hz)
        check_rates(self.decision_hz, self.cmd_hz, cutoff_hz=self.cutoff_hz)
        self.wn = self.cutoff_hz / nyquist(self.cmd_hz)     # normalised to command Nyquist
        self.sos = signal.butter(int(p['order']), self.wn, btype='low', output='sos')
        self.gate_n = int(round(float(p['gate_s']) * self.cmd_hz))
        self.reset()

    def describe(self):
        return (f'gate {self.p["gate_s"]:.2f} s ({self.gate_n} samples), low-pass order '
                f'{int(self.p["order"])} at {self.cutoff_hz:.2f} Hz = {self.p["cutoff_frac"]:.2f} x '
                f'decision Nyquist {nyquist(self.decision_hz):.1f} Hz (Wn = {self.wn:.3f} of '
                f'command Nyquist {nyquist(self.cmd_hz):.1f} Hz)')

    def reset(self):
        self.zi = np.zeros((self.sos.shape[0], len(self.joints), 2))
        self.dir = None
        self.cand = None
        self.count = 0
        self.x_last = np.zeros(len(self.joints))

    def _direction(self, v):
        a = np.abs(v[self.joints])
        k = int(np.argmax(a))
        if a[k] < self.p['deadband'] * self.p['speed']:
            return None
        return (k, 1 if v[self.joints[k]] > 0 else -1)

    def _gate(self, v):
        d = self._direction(v)
        if self.gate_n <= 1:
            self.dir = d
        else:
            if d == self.cand:
                self.count += 1
            else:
                self.cand, self.count = d, 1
            if self.count >= self.gate_n:
                self.dir = self.cand
        x = np.zeros(len(self.joints))
        if self.dir is None:
            if d is None:
                pass                        # resting and confirmed resting
            else:
                x = self.x_last.copy() if self.gate_n > 1 else x   # unconfirmed start: hold
        else:
            k, s = self.dir
            if d == self.dir:
                x[k] = v[self.joints[k]]   # pass the accepted joint only (noise and all)
            else:
                x = self.x_last.copy()      # unconfirmed change / drop-out: hold
        self.x_last = x
        return x

    def step(self, v):
        x = self._gate(np.asarray(v, dtype=float))
        y, self.zi = signal.sosfilt(self.sos, x[:, None], axis=1, zi=self.zi)
        out = np.zeros(6)
        out[self.joints] = y[:, 0]
        return out

    def process_block(self, V):
        """Same result as calling step() on every row (filter is linear + stateful)."""
        X = np.stack([self._gate(np.asarray(v, dtype=float)) for v in V])
        Y, self.zi = signal.sosfilt(self.sos, X.T, axis=1, zi=self.zi)
        out = np.zeros((len(V), 6))
        out[:, self.joints] = Y.T
        return out


# --------------------------------------------------------------- metrics
def sparc(speed, fs, padlevel=4, fc=10.0, amp_th=0.05):
    """Spectral arc length (Balasubramanian et al. 2015; reference impl.
    siva82kb/SPARC). Closer to 0 = smoother. fc is clipped to the Nyquist."""
    speed = np.asarray(speed, dtype=float)
    if len(speed) < 4 or np.max(np.abs(speed)) <= 0:
        return np.nan
    fc = min(fc, nyquist(fs))
    nfft = int(2 ** (np.ceil(np.log2(len(speed))) + padlevel))
    f = np.arange(0, fs, fs / nfft)
    mf = np.abs(np.fft.fft(speed, nfft))
    mf = mf / mf.max()
    sel = f <= fc
    f_sel, mf_sel = f[sel], mf[sel]
    inx = np.flatnonzero(mf_sel >= amp_th)
    f_sel, mf_sel = f_sel[inx[0]:inx[-1] + 1], mf_sel[inx[0]:inx[-1] + 1]
    if len(f_sel) < 2:
        return 0.0
    return -float(np.sum(np.sqrt((np.diff(f_sel) / (f_sel[-1] - f_sel[0])) ** 2
                                 + np.diff(mf_sel) ** 2)))


def ldlj(speed, fs):
    """Log dimensionless jerk of a speed profile (Balasubramanian 2015).
    More negative = jerkier."""
    speed = np.asarray(speed, dtype=float)
    vpeak = np.max(np.abs(speed))
    if len(speed) < 4 or vpeak <= 0:
        return np.nan
    dt = 1.0 / fs
    T = len(speed) * dt
    jerk = np.diff(speed, 2) / dt ** 2
    integral = np.sum(jerk ** 2) * dt
    if integral <= 0:
        return np.nan          # perfectly flat profile: LDLJ undefined
    return -float(np.log(T ** 3 / vpeak ** 2 * integral))


def label_to_velocity(labels, n_classes, speed):
    return np.stack([class_to_velocity(int(c), n_classes, speed) for c in labels])


def _dir_of(V, speed, frac=0.5):
    """Per-sample dominant (joint, sign) code: 0 = still, else +-(joint+1)."""
    a = np.abs(V[:, list(DRIVEN)])
    k = np.argmax(a, axis=1)
    mag = a[np.arange(len(V)), k]
    sgn = np.sign(V[np.arange(len(V)), np.array(DRIVEN)[k]])
    code = (k + 1) * sgn
    code[mag < frac * speed] = 0
    return code.astype(int)


def segments(mask):
    """(start, end) index pairs of True runs."""
    m = np.r_[False, np.asarray(mask, bool), False]
    d = np.diff(m.astype(int))
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


# ------------------------------------------------------ tuning objective
# Shared by train_reducer, train_mitigator and compare_stages so the
# Butterworth reducer and the learned mitigator are tuned the same way.
MIN_CORRECT = 0.8     # keep >= 80 % of the raw decoder's correct-direction time
MIN_MOVE = 0.8        # keep >= 80 % of the raw decoder's movement during cues
JERK_FLOOR = 1e-3     # jerk ratio floor: a still arm (jerk 0) must not score log10(0) = -inf


def log_ratio(m, r):
    """log10(m / r), floored at JERK_FLOOR so a motionless output can't win the cost."""
    return float(np.log10(max(m, JERK_FLOOR * r, 1e-12) / max(r, 1e-12)))


def objective_cost(m, ref_list, ms, w_jerk, w_flicker):
    """cost = NRMSE + w_jerk*log10(jerk ratio) + w_flicker*log10(reversal ratio)."""
    jerk = np.mean([log_ratio(a['rms_jerk'], r['rms_jerk']) for a, r in zip(ms, ref_list)])
    flick = np.mean([np.log10((a['reversals_per_min'] + 1) / (r['reversals_per_min'] + 1))
                     for a, r in zip(ms, ref_list)])
    return float(m['tracking_nrmse'] + w_jerk * jerk + w_flicker * flick)


def tuning_limits(raw, min_correct=MIN_CORRECT, min_move=MIN_MOVE):
    """Constraints relative to the raw decoder (metrics dict of the unmitigated stream)."""
    return dict(correct_pct=min_correct * raw['correct_pct'],
                cue_moving_pct=min_move * raw['cue_moving_pct'])


def feasible(m, limits):
    return all(m.get(k, -np.inf) >= v for k, v in limits.items())


def limits_str(limits):
    return (f'correct-dir >= {limits["correct_pct"]:.1f}%, '
            f'moving during cues >= {limits["cue_moving_pct"]:.1f}%')


def evaluate(V, truth, fs, speed, n_classes=5, rest=None, lag_s=1.0):
    """Output-quality metrics of a command stream V (n, 6) against the true cue.

    truth: per-sample true class (rest = n_classes-1). Movement segments for
    SPARC / LDLJ are the cue intervals extended by lag_s (decoder window lag).
    """
    rest = n_classes - 1 if rest is None else rest
    truth = np.asarray(truth)
    ideal = label_to_velocity(truth, n_classes, speed)
    sp = np.linalg.norm(V[:, list(DRIVEN)], axis=1)
    out_dir, want_dir = _dir_of(V, speed), _dir_of(ideal, speed)
    is_rest = truth == rest
    cue = ~is_rest
    dt = 1.0 / fs

    jerk = np.diff(V[:, list(DRIVEN)], 2, axis=0) / dt ** 2
    moving = out_dir != 0
    onsets = np.flatnonzero(np.diff(moving.astype(int)) == 1) + 1
    rest_min = is_rest.sum() * dt / 60.0

    nz = out_dir[out_dir != 0]
    reversals = int(np.sum(nz[1:] != nz[:-1]))     # direction changes, ignoring stops
    lat = []
    sp_seg, lj_seg = [], []
    lag = int(round(lag_s * fs))
    for a, b in segments(cue):
        want = want_dir[a]
        hit = np.flatnonzero(out_dir[a:b] == want)
        if len(hit):
            lat.append(hit[0] * dt)
        e = min(len(sp), b + lag)
        sp_seg.append(sparc(sp[a:e], fs))
        lj_seg.append(ldlj(sp[a:e], fs))

    return dict(
        tracking_nrmse=float(np.sqrt(np.mean(np.sum((V - ideal) ** 2, axis=1))) / speed),
        rms_jerk=float(np.sqrt(np.mean(np.sum(jerk ** 2, axis=1)))),
        sparc=float(np.nanmean(sp_seg)) if sp_seg else np.nan,
        ldlj=float(np.nanmean(lj_seg)) if lj_seg else np.nan,
        correct_pct=float(100 * np.mean(out_dir[cue] == want_dir[cue])) if cue.any() else np.nan,
        wrong_pct=float(100 * np.mean((out_dir[cue] != want_dir[cue]) & (out_dir[cue] != 0)))
        if cue.any() else np.nan,
        # time the arm moves at all during cues, and how much of that movement
        # goes the cued way. Standing still can't fake either of these
        # (it can fake NRMSE, which rewards a still arm).
        cue_moving_pct=float(100 * np.mean(out_dir[cue] != 0)) if cue.any() else np.nan,
        dir_precision=float(np.mean(out_dir[cue][out_dir[cue] != 0] == want_dir[cue][out_dir[cue] != 0]))
        if cue.any() and (out_dir[cue] != 0).any() else np.nan,
        rest_moving_pct=float(100 * np.mean(moving[is_rest])) if is_rest.any() else np.nan,
        false_starts_per_min=float(np.sum(is_rest[onsets]) / rest_min) if rest_min > 0 else np.nan,
        direction_switches_per_min=float(np.sum(np.diff(out_dir) != 0) / (len(V) * dt / 60.0)),
        reversals_per_min=float(reversals / (len(V) * dt / 60.0)),
        latency_s=float(np.median(lat)) if lat else np.nan,
        cues_reached_pct=float(100 * len(lat) / max(1, len(segments(cue)))),
    )
