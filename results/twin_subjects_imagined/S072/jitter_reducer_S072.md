# Jitter reducer - S072 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S072.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.6, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.998 ± 0.089 | 138 ± 8 | -2.42 ± 0.00 | -18.0 | 52.6 ± 22.9 | 47.0 ± 23.4 | 1.9 ± 1.0 | 20.2 ± 1.6 | 0.93 ± 0.43 |
| decision filter only | 0.954 ± 0.100 | 120 ± 8 | -2.67 ± 0.01 | -18.3 ± 0.0 | 48.9 ± 22.5 | 41.6 ± 22.7 | 16.9 ± 1.6 | 16.8 ± 1.1 | 0.83 ± 0.17 |
| command reducer only | 0.977 ± 0.074 | 1 ± 0 | -2.42 ± 0.05 | -8.4 ± 1.3 | 47.7 ± 20.1 | 47.7 ± 20.0 | 6.8 ± 0.1 | 17.5 ± 0.4 | 1.00 ± 0.04 |
| reduced (both stages) | 0.942 ± 0.080 | 1 ± 0 | -2.32 ± 0.06 | -8.8 ± 1.0 | 44.8 ± 20.0 | 43.6 ± 19.5 | 13.0 ± 0.4 | 15.3 ± 1.2 | 1.20 ± 0.09 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S072.png)
