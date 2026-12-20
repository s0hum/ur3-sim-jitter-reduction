# Jitter reducer - S020 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S020.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.020 ± 0.121 | 184 ± 27 | -2.55 ± 0.11 | -18.1 ± 0.0 | 32.7 ± 15.2 | 49.4 ± 30.0 | 6.8 ± 2.0 | 27.3 ± 13.7 | 0.58 ± 0.52 |
| decision filter only | 0.993 ± 0.181 | 88 ± 3 | -2.72 ± 0.20 | -17.5 ± 0.0 | 28.4 ± 18.4 | 39.9 ± 37.5 | 2.0 ± 1.0 | 5.4 ± 1.5 | 1.00 ± 0.60 |
| command reducer only | 0.913 ± 0.135 | 0 ± 0 | -2.25 ± 0.08 | -8.2 ± 0.7 | 25.3 ± 15.8 | 36.4 ± 32.1 | 6.8 ± 2.0 | 13.7 ± 8.8 | 1.98 ± 0.96 |
| reduced (both stages) | 0.990 ± 0.190 | 0 ± 0 | -3.01 ± 0.68 | -4.7 ± 2.2 | 22.8 ± 17.1 | 39.1 ± 36.6 | 6.3 ± 3.4 | 5.4 ± 1.5 | 1.64 ± 0.70 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S020.png)
