# Jitter reducer - S034 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S034.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.018 ± 0.051 | 172 ± 17 | -2.41 ± 0.00 | -17.6 ± 0.1 | 43.2 ± 12.2 | 45.7 ± 17.8 | 5.8 | 29.8 ± 8.3 | 1.82 ± 0.36 |
| decision filter only | 0.982 ± 0.044 | 152 ± 14 | -2.71 ± 0.06 | -18.2 ± 0.2 | 39.3 ± 12.4 | 39.3 ± 16.3 | 17.5 ± 5.8 | 22.2 ± 6.6 | 1.83 ± 0.33 |
| command reducer only | 0.983 ± 0.031 | 2 ± 0 | -2.34 ± 0.02 | -10.0 ± 0.5 | 38.2 ± 11.9 | 44.0 ± 18.4 | 9.3 ± 1.5 | 20.2 ± 6.6 | 2.23 ± 0.25 |
| reduced (both stages) | 0.956 ± 0.028 | 2 ± 0 | -2.38 ± 0.04 | -10.2 ± 0.2 | 34.1 ± 11.4 | 38.7 ± 18.0 | 14.6 ± 2.9 | 17.3 ± 6.1 | 2.17 ± 0.31 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S034.png)
