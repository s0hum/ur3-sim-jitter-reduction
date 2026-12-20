# Jitter reducer - S034 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S034.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.014 ± 0.031 | 157 ± 12 | -2.46 ± 0.03 | -17.5 ± 0.1 | 49.2 ± 18.8 | 42.0 ± 13.2 | 2.4 ± 0.5 | 24.6 ± 6.1 | 1.23 ± 0.95 |
| decision filter only | 0.997 ± 0.021 | 119 ± 4 | -2.61 ± 0.03 | -18.0 ± 0.1 | 44.8 ± 19.6 | 38.2 ± 12.6 | 11.7 ± 2.9 | 15.4 ± 2.7 | 0.85 ± 0.21 |
| command reducer only | 0.997 ± 0.021 | 3 ± 0 | -2.44 ± 0.02 | -8.2 ± 2.5 | 46.1 ± 18.0 | 41.9 ± 13.0 | 9.3 ± 0.5 | 23.4 ± 6.8 | 1.15 ± 0.64 |
| reduced (both stages) | 0.996 ± 0.013 | 2 ± 0 | -2.44 ± 0.02 | -8.6 ± 1.9 | 42.1 ± 18.7 | 38.3 ± 11.7 | 11.2 ± 0.5 | 15.4 ± 2.7 | 1.08 ± 0.20 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S034.png)
