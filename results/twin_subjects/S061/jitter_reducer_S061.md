# Jitter reducer - S061 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S061.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.017 ± 0.075 | 191 ± 32 | -2.44 ± 0.03 | -17.5 ± 0.1 | 27.5 ± 12.1 | 45.5 ± 15.3 | 3.8 ± 1.9 | 37.2 ± 10.8 | 2.04 ± 0.17 |
| decision filter only | 1.011 ± 0.075 | 159 ± 29 | -2.44 ± 0.01 | -17.4 ± 0.1 | 27.5 ± 12.8 | 42.2 ± 15.6 | 1.9 ± 0.9 | 26.2 ± 8.9 | 1.97 ± 0.21 |
| command reducer only | 0.951 ± 0.047 | 2 ± 0 | -2.15 ± 0.00 | -10.6 ± 0.8 | 24.4 ± 11.9 | 39.0 ± 13.4 | 14.6 ± 5.2 | 24.0 ± 8.2 | 2.13 ± 0.11 |
| reduced (both stages) | 0.972 ± 0.054 | 2 ± 0 | -2.19 ± 0.04 | -9.3 ± 1.7 | 24.4 ± 12.5 | 37.0 ± 13.9 | 9.4 ± 3.8 | 19.2 ± 6.7 | 2.32 ± 0.30 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S061.png)
