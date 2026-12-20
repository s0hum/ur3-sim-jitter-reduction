# Jitter reducer - S107 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S107.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.180 ± 0.004 | 205 ± 11 | -2.45 ± 0.01 | -17.8 ± 0.2 | 25.7 ± 2.6 | 72.9 ± 1.6 | 1.9 ± 0.9 | 39.8 ± 3.8 | 1.44 ± 0.29 |
| decision filter only | 1.175 ± 0.008 | 168 ± 6 | -2.51 ± 0.04 | -18.1 ± 0.2 | 24.9 ± 4.5 | 71.4 ± 2.4 | 5.7 ± 2.8 | 26.4 ± 2.9 | 1.14 ± 0.56 |
| command reducer only | 1.099 ± 0.015 | 1 ± 0 | -2.40 ± 0.03 | -8.7 ± 0.5 | 23.1 ± 4.0 | 67.4 ± 4.8 | 13.2 ± 1.9 | 24.2 ± 0.2 | 1.41 ± 0.51 |
| reduced (both stages) | 1.118 ± 0.015 | 1 ± 0 | -2.43 ± 0.02 | -7.3 ± 1.8 | 23.0 ± 5.1 | 67.0 ± 6.0 | 12.8 ± 4.3 | 20.9 ± 0.2 | 1.08 ± 1.08 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S107.png)
