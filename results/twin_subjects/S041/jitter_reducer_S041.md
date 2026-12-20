# Jitter reducer - S041 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S041.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.997 ± 0.189 | 177 ± 25 | -2.47 ± 0.05 | -17.7 ± 0.2 | 41.6 ± 29.6 | 50.1 ± 33.8 | 9.3 ± 2.4 | 29.0 ± 7.6 | 1.36 ± 0.76 |
| decision filter only | 0.912 ± 0.156 | 130 ± 10 | -2.88 ± 0.21 | -18.4 ± 0.1 | 37.6 ± 29.9 | 38.2 ± 25.7 | 19.0 ± 6.3 | 15.1 ± 3.4 | 1.38 ± 0.68 |
| command reducer only | 0.934 ± 0.162 | 1 ± 0 | -2.27 ± 0.07 | -9.4 ± 0.7 | 35.6 ± 28.6 | 44.1 ± 32.5 | 14.6 ± 5.8 | 17.3 ± 5.1 | 1.83 ± 0.69 |
| reduced (both stages) | 0.877 ± 0.140 | 1 ± 0 | -2.20 ± 0.09 | -9.2 ± 0.3 | 34.4 ± 28.4 | 38.0 ± 25.8 | 18.0 ± 2.4 | 13.4 ± 1.7 | 1.90 ± 0.76 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S041.png)
