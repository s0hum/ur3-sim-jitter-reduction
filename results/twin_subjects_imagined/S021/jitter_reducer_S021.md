# Jitter reducer - S021 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S021.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.1 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.120 ± 0.038 | 198 ± 11 | -2.65 ± 0.23 | -18.3 | 43.4 ± 12.5 | 43.4 ± 0.7 | 8.5 ± 6.6 | 28.1 ± 4.6 | 0.23 ± 0.23 |
| decision filter only | 1.102 ± 0.017 | 87 ± 3 | -2.59 ± 0.16 | -17.4 ± 0.1 | 41.1 ± 18.4 | 38.3 ± 0.9 | 2.4 ± 2.4 | 5.3 | 0.00 |
| command reducer only | 1.038 ± 0.032 | 1 ± 0 | -2.49 ± 0.03 | -8.3 ± 1.8 | 37.7 ± 11.8 | 38.0 ± 2.0 | 16.5 ± 2.4 | 12.7 ± 1.2 | 0.60 ± 0.60 |
| reduced (both stages) | 1.086 ± 0.019 | 1 ± 0 | -2.26 ± 0.15 | 2.0 ± 9.8 | 39.7 ± 16.8 | 36.6 ± 1.0 | 3.8 | 5.0 ± 0.2 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S021.png)
