# Jitter reducer - S028 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S028.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.069 ± 0.027 | 181 ± 14 | -2.49 ± 0.11 | -17.7 ± 0.1 | 22.4 ± 12.0 | 45.1 ± 2.6 | 9.8 ± 2.9 | 25.6 ± 2.2 | 1.14 ± 0.48 |
| decision filter only | 1.061 ± 0.043 | 105 ± 4 | -2.51 ± 0.02 | -17.5 ± 0.1 | 15.5 ± 12.2 | 38.9 ± 1.2 | 2.9 ± 1.0 | 8.8 | 1.61 ± 0.65 |
| command reducer only | 1.011 ± 0.015 | 2 ± 0 | -2.26 ± 0.04 | -11.0 ± 0.5 | 18.6 ± 11.6 | 39.5 ± 2.5 | 16.6 ± 2.9 | 15.4 ± 0.7 | 1.70 ± 0.40 |
| reduced (both stages) | 1.041 ± 0.054 | 1 ± 0 | -2.12 ± 0.18 | -9.3 ± 0.2 | 13.2 ± 10.8 | 36.0 ± 1.2 | 5.4 ± 2.4 | 8.8 | 1.89 ± 0.78 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S028.png)
