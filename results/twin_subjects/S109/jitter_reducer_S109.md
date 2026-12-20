# Jitter reducer - S109 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S109.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.995 ± 0.044 | 209 ± 5 | -2.59 ± 0.13 | -17.9 ± 0.0 | 45.8 ± 4.9 | 41.2 ± 0.8 | 8.3 ± 0.5 | 39.8 ± 3.7 | 0.63 ± 0.63 |
| decision filter only | 0.997 ± 0.003 | 128 ± 4 | -2.70 ± 0.22 | -17.8 ± 0.1 | 42.3 ± 0.1 | 35.2 ± 3.2 | 5.9 ± 2.9 | 16.3 ± 0.2 | 0.95 ± 0.95 |
| command reducer only | 0.932 ± 0.034 | 2 ± 0 | -2.49 ± 0.22 | -11.0 ± 0.1 | 39.0 ± 3.6 | 37.9 ± 1.8 | 16.1 ± 0.5 | 23.2 ± 2.7 | 1.14 ± 0.60 |
| reduced (both stages) | 0.984 ± 0.013 | 1 ± 0 | -2.52 ± 0.25 | -10.0 ± 0.4 | 38.3 ± 2.6 | 34.2 ± 3.7 | 8.8 ± 3.9 | 15.4 ± 0.2 | 1.14 ± 1.14 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S109.png)
