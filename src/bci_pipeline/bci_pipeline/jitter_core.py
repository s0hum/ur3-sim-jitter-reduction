"""ROS-free jitter logic shared by the live nodes AND the offline trainer.

Everything that touches a signal lives here, so the arm in Gazebo and the
offline training/evaluation run literally the same code:

  DecisionFilter   decision-level smoothing / idle gate (jitter_filter node)
  map_probs        probabilities -> 6 joint velocities (command_mapper node)
  JitterInjector   BCI-realistic command jitter        (jitter_injector node)
  JitterReducer    command-level gate + low-pass       (jitter_reducer node)
  metrics          SPARC, LDLJ, jerk, false starts, latency (offline only)

Sampling rates and Nyquist
--------------------------
There are three streams, each with its own Nyquist frequency (fs / 2):

  stream          rate (fs)    Nyquist   what lives there
  EEG             160 Hz       80 Hz     8-30 Hz band-pass, 60 Hz notch
  decisions         4 Hz        2 Hz     decoder output -> intended motion
  commands         50 Hz       25 Hz     joint velocities + injected jitter

Two rules keep the pipeline consistent when any rate changes:

  1. Anything injected into a stream must sit below that stream's Nyquist,
     or it aliases. A 4-6 Hz tremor CANNOT be represented in the 4 Hz
     decision stream (Nyquist 2 Hz), so it is injected at the 50 Hz command
     level. check_rates() refuses configurations that would alias.

  2. The decoder can only change its mind 4 times a second, so the user's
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
DECISION_HZ = 4.0       # eeg_decoder / fake_decoder output rate
CMD_HZ = 50.0           # command_mapper publishing rate
TREMOR_BAND = (4.0, 6.0)    # Parkinsonian rest tremor (research plan noise model)


def nyquist(fs):
    return float(fs) / 2.0


def check_rates(decision_hz=DECISION_HZ, cmd_hz=CMD_HZ, tremor_hz=None, cutoff_hz=None):
    """Raise ValueError if any frequency would alias in the stream it lives in."""
    if cmd_hz <= decision_hz:
        raise ValueError(f'command rate {cmd_hz} Hz must exceed decision rate {decision_hz} Hz')
    if tremor_hz is not None and tremor_hz > 0 and tremor_hz >= nyquist(cmd_hz):
        raise ValueError(
            f'tremor {tremor_hz} Hz >= command Nyquist {nyquist(cmd_hz)} Hz: it would alias. '
            f'Raise cmd_hz above {2 * tremor_hz:.0f} Hz.')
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


# ------------------------------------------------------ jitter injection
INJECTION_DEFAULTS = dict(
    sigma=0.03,             # rad/s, additive Gaussian noise on driven joints
    tremor_amp=0.05,        # rad/s, sinusoidal tremor amplitude
    tremor_hz=5.0,          # Hz, inside the 4-6 Hz Parkinsonian band
    spurious_per_min=6.0,   # false activations inserted per minute
    spurious_s=0.25,        # length of each false activation (= 1 decision @ 4 Hz)
    drop_prob=0.05,         # per command: dropped -> controller holds last command
    speed=0.3,              # rad/s, magnitude of an inserted spurious command
    seed=0,
)


class JitterInjector:
    """BCI-realistic jitter on the 50 Hz command stream (research plan, Phase 3):

      - spurious command insertion (false activation) at spurious_per_min
      - additive Gaussian noise (sigma)
      - 4-6 Hz tremor oscillation (tremor_amp, tremor_hz)
      - command dropping: the controller holds the previous command

    The random generator is advanced by the same amount every step regardless
    of the input, so one seed gives one fixed noise realisation: the jittered
    and the reduced runs see identical injected jitter.
    """

    def __init__(self, cmd_hz=CMD_HZ, joints=DRIVEN, **params):
        p = dict(INJECTION_DEFAULTS)
        p.update({k: v for k, v in params.items() if v is not None})
        self.p = p
        self.cmd_hz = float(cmd_hz)
        self.joints = list(joints)
        check_rates(cmd_hz=self.cmd_hz, decision_hz=min(DECISION_HZ, self.cmd_hz / 2),
                    tremor_hz=p['tremor_hz'] if p['tremor_amp'] > 0 else None)
        self.reset()

    def reset(self):
        p = self.p
        self.rng = np.random.default_rng(int(p['seed']))
        self.phase = self.rng.uniform(0, 2 * np.pi, len(self.joints))
        self.n = 0
        self.burst_left = 0
        self.burst = np.zeros(6)
        self.last = np.zeros(6)

    def step(self, v):
        p, rng = self.p, self.rng
        v = np.asarray(v, dtype=float).copy()
        t = self.n / self.cmd_hz
        self.n += 1
        # fixed number of draws per step (see class docstring)
        u_spur, u_drop = rng.random(2)
        j_spur = self.joints[int(rng.integers(len(self.joints)))]
        s_spur = 1.0 if rng.random() < 0.5 else -1.0
        noise = rng.normal(0.0, 1.0, len(self.joints))

        if self.burst_left == 0 and u_spur < p['spurious_per_min'] / 60.0 / self.cmd_hz:
            self.burst = np.zeros(6)
            self.burst[j_spur] = s_spur * p['speed']
            self.burst_left = max(1, int(round(p['spurious_s'] * self.cmd_hz)))
        if self.burst_left > 0:
            v = self.burst.copy()               # decoder "said" the wrong thing
            self.burst_left -= 1
        v[self.joints] += p['sigma'] * noise
        if p['tremor_amp'] > 0:
            v[self.joints] += p['tremor_amp'] * np.sin(2 * np.pi * p['tremor_hz'] * t + self.phase)
        if u_drop < p['drop_prob']:
            v = self.last.copy()                # lost command: controller holds last
        self.last = v
        return v

    def process_block(self, V):
        return np.stack([self.step(v) for v in V])


# -------------------------------------------------------- jitter reducer
REDUCER_DEFAULTS = dict(
    gate_s=0.2,          # a new direction must persist this long (s) before it passes
    cutoff_frac=0.5,     # low-pass cutoff as a fraction of the DECISION Nyquist
    order=2,             # Butterworth order
    deadband=0.5,        # |v| below deadband*speed counts as "rest"
    speed=0.3,           # rad/s, nominal command speed (same as command_mapper)
)


class JitterReducer:
    """Command-level jitter reducer, sits between the injector and the controller.

      1. direction gate - the dominant (joint, sign) must persist gate_s seconds
         before it is accepted; until then the last accepted command is held.
         Removes spurious bursts and drop-outs shorter than gate_s, and anything
         on a joint other than the accepted one.
      2. causal Butterworth low-pass at cutoff_frac x decision Nyquist
         (see module docstring) - removes Gaussian noise and the 4-6 Hz tremor
         and rounds off the 4 Hz decision staircase.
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
        rest_moving_pct=float(100 * np.mean(moving[is_rest])) if is_rest.any() else np.nan,
        false_starts_per_min=float(np.sum(is_rest[onsets]) / rest_min) if rest_min > 0 else np.nan,
        direction_switches_per_min=float(np.sum(np.diff(out_dir) != 0) / (len(V) * dt / 60.0)),
        reversals_per_min=float(reversals / (len(V) * dt / 60.0)),
        latency_s=float(np.median(lat)) if lat else np.nan,
        cues_reached_pct=float(100 * len(lat) / max(1, len(segments(cue)))),
    )
