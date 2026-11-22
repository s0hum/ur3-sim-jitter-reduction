# Jitter reducer - S001 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S001.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with 10 fresh injection seeds (mean ± sd across seeds).

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Tremor (5 Hz) is injected at the command level because it is above the decision Nyquist. Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- injection used for training/eval: `{"sigma": 0.03, "tremor_amp": 0.05, "tremor_hz": 5.0, "spurious_per_min": 6.0, "spurious_s": 0.25, "drop_prob": 0.05, "seed": 0, "speed": 0.3}`

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| clean (no jitter, no filter) | 0.915 | 150 | -2.94 | -18.0 | 30.5 | 31.3 | 15.1 | 19.7 | 2.24 |
| jittered (no reduction) | 0.949 ± 0.003 | 310 ± 2 | -3.20 ± 0.04 | -18.8 ± 0.0 | 30.4 ± 0.2 | 32.4 ± 0.3 | 17.6 ± 1.1 | 26.1 ± 1.2 | 2.19 ± 0.15 |
| decision filter only | 0.943 ± 0.003 | 298 ± 2 | -3.24 ± 0.06 | -18.8 ± 0.0 | 28.3 ± 0.2 | 31.4 ± 0.4 | 16.2 ± 0.9 | 21.0 ± 1.0 | 2.35 ± 0.15 |
| command reducer only | 0.885 ± 0.002 | 2 ± 0 | -2.58 ± 0.03 | -10.3 ± 0.1 | 26.6 ± 0.3 | 30.7 ± 0.4 | 15.5 ± 0.5 | 15.1 ± 0.3 | 2.28 ± 0.04 |
| reduced (both stages) | 0.893 ± 0.002 | 2 ± 0 | -2.88 ± 0.12 | -10.0 ± 0.1 | 25.1 ± 0.3 | 30.3 ± 0.3 | 12.7 ± 0.8 | 13.0 ± 0.3 | 2.47 ± 0.04 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S001.png)
