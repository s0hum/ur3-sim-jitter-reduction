# Jitter reducer - S097 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S097.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.077 ± 0.054 | 201 ± 5 | -2.86 ± 0.13 | -18.2 ± 0.1 | 22.5 ± 15.1 | 52.8 ± 5.1 | 14.1 ± 1.5 | 36.3 ± 4.1 | 2.31 ± 1.15 |
| decision filter only | 1.004 ± 0.021 | 74 ± 9 | -2.43 ± 0.00 | -17.4 ± 0.1 | 14.9 ± 11.7 | 46.1 ± 2.3 | 1.0 ± 1.0 | 5.1 ± 2.2 | 1.08 ± 1.08 |
| command reducer only | 1.038 ± 0.037 | 1 ± 0 | -2.38 ± 0.04 | -9.4 ± 0.7 | 18.5 ± 13.8 | 51.3 ± 2.5 | 14.1 ± 0.5 | 19.8 ± 2.7 | 0.62 ± 0.62 |
| reduced (both stages) | 0.989 ± 0.040 | 0 ± 0 | -2.02 ± 0.07 | -6.1 ± 1.2 | 12.9 ± 8.3 | 41.5 ± 4.9 | 3.4 ± 0.5 | 5.1 ± 2.2 | 0.46 ± 0.46 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S097.png)
