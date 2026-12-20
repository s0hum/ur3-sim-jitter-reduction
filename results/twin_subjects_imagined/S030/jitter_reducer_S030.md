# Jitter reducer - S030 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S030.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.147 ± 0.017 | 182 ± 5 | -2.60 ± 0.13 | -17.8 ± 0.1 | 29.3 ± 6.3 | 60.7 ± 4.8 | 5.8 ± 3.8 | 30.2 ± 4.1 | 1.50 ± 0.23 |
| decision filter only | 1.162 ± 0.049 | 111 ± 20 | -2.75 ± 0.17 | -17.4 ± 0.0 | 22.6 ± 5.8 | 58.0 ± 7.1 | 1.0 ± 1.0 | 11.4 ± 4.6 | 1.72 ± 0.49 |
| command reducer only | 1.078 ± 0.030 | 1 ± 0 | -2.35 ± 0.10 | -10.0 ± 0.1 | 25.9 ± 4.4 | 53.8 ± 2.9 | 13.4 ± 2.9 | 22.0 ± 1.7 | 1.71 ± 0.58 |
| reduced (both stages) | 1.138 ± 0.060 | 1 ± 0 | -2.97 ± 0.51 | -6.3 ± 3.1 | 20.6 ± 6.6 | 56.4 ± 7.6 | 6.7 ± 2.9 | 11.4 ± 4.6 | 1.33 ± 1.33 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S030.png)
