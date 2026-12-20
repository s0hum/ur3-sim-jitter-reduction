# Jitter reducer - S084 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S084.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.960 ± 0.032 | 178 ± 3 | -2.71 ± 0.04 | -18.0 ± 0.0 | 25.5 ± 12.6 | 40.3 ± 11.4 | 7.8 ± 1.0 | 29.0 ± 1.7 | 1.20 ± 0.00 |
| decision filter only | 0.933 ± 0.033 | 116 ± 2 | -2.70 ± 0.04 | -17.7 ± 0.0 | 21.0 ± 14.3 | 33.3 ± 12.9 | 5.9 | 11.7 ± 0.5 | 2.03 ± 1.33 |
| command reducer only | 0.895 ± 0.034 | 2 ± 0 | -2.23 ± 0.03 | -10.9 ± 0.5 | 22.4 ± 12.7 | 34.6 ± 12.6 | 12.2 ± 3.4 | 17.1 ± 0.5 | 1.63 ± 0.81 |
| reduced (both stages) | 0.899 ± 0.036 | 1 ± 0 | -2.25 ± 0.04 | -10.0 ± 0.1 | 19.9 ± 13.8 | 30.1 ± 12.4 | 7.3 ± 1.5 | 11.7 ± 0.5 | 1.27 ± 0.59 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S084.png)
