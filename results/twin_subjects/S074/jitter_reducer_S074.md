# Jitter reducer - S074 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S074.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.045 ± 0.053 | 191 ± 1 | -2.46 ± 0.01 | -17.5 ± 0.1 | 36.8 ± 13.0 | 48.2 ± 13.0 | 4.4 ± 1.5 | 34.1 ± 1.0 | 1.23 ± 0.12 |
| decision filter only | 1.007 ± 0.074 | 129 ± 6 | -2.50 ± 0.06 | -17.5 ± 0.2 | 35.0 ± 12.6 | 39.4 ± 12.8 | 4.4 ± 0.5 | 15.4 ± 0.7 | 1.35 ± 0.25 |
| command reducer only | 0.970 ± 0.060 | 1 ± 0 | -2.28 ± 0.01 | -10.2 ± 0.2 | 29.7 ± 11.9 | 42.1 ± 11.0 | 14.6 ± 3.9 | 22.2 ± 0.7 | 1.58 ± 0.06 |
| reduced (both stages) | 0.980 ± 0.062 | 1 ± 0 | -2.29 ± 0.11 | -7.7 ± 0.7 | 30.2 ± 10.0 | 37.2 ± 10.5 | 8.8 ± 1.0 | 14.9 ± 0.2 | 1.63 ± 0.33 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S074.png)
