# Jitter reducer - S086 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S086.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.056 ± 0.107 | 184 ± 5 | -2.48 ± 0.05 | -17.9 ± 0.2 | 37.9 ± 33.9 | 57.1 ± 32.0 | 12.3 | 25.2 ± 3.1 | 1.46 ± 0.70 |
| decision filter only | 1.113 ± 0.059 | 111 ± 10 | -2.42 ± 0.00 | -17.3 | 33.9 ± 25.4 | 62.0 ± 29.5 | 0.0 | 9.1 ± 1.4 | 1.45 ± 0.05 |
| command reducer only | 0.996 ± 0.087 | 1 ± 0 | -2.38 ± 0.01 | -10.9 ± 0.4 | 32.4 ± 28.4 | 50.6 ± 27.1 | 15.6 ± 2.4 | 15.4 ± 1.9 | 0.94 ± 0.08 |
| reduced (both stages) | 1.114 ± 0.027 | 1 ± 0 | -2.38 ± 0.04 | -4.3 ± 1.2 | 28.5 ± 20.5 | 60.0 ± 24.8 | 4.7 ± 0.9 | 9.1 ± 1.4 | 1.88 ± 0.24 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S086.png)
