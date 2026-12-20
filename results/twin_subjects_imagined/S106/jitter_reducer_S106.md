# Jitter reducer - S106 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S106.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.033 ± 0.109 | 162 ± 4 | -2.96 ± 0.52 | -17.7 ± 0.1 | 18.0 ± 0.5 | 54.1 ± 11.5 | 8.5 ± 0.9 | 23.0 ± 2.9 | 1.81 ± 0.35 |
| decision filter only | 1.026 ± 0.112 | 131 ± 6 | -2.49 ± 0.04 | -17.6 ± 0.0 | 15.3 ± 0.2 | 49.8 ± 13.0 | 4.7 ± 0.9 | 16.3 ± 2.9 | 2.45 ± 0.05 |
| command reducer only | 0.987 ± 0.108 | 2 ± 0 | -2.15 ± 0.10 | -10.7 ± 0.1 | 15.0 ± 0.0 | 46.8 ± 13.5 | 10.4 ± 2.8 | 16.8 ± 3.4 | 2.46 ± 0.12 |
| reduced (both stages) | 1.001 ± 0.109 | 1 ± 0 | -2.08 ± 0.18 | -10.2 ± 0.2 | 12.6 ± 0.1 | 45.2 ± 13.9 | 9.4 ± 0.9 | 14.4 ± 2.9 | 2.71 ± 0.01 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S106.png)
