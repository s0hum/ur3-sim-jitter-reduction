# Jitter reducer - S084 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S084.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.139 ± 0.015 | 202 ± 13 | -2.62 ± 0.20 | -18.3 ± 0.1 | 27.6 ± 9.1 | 62.0 ± 5.1 | 11.2 ± 1.5 | 36.8 ± 5.1 | 1.01 ± 0.35 |
| decision filter only | 1.134 ± 0.009 | 130 ± 20 | -2.47 ± 0.00 | -17.7 ± 0.1 | 27.1 ± 12.3 | 58.8 ± 7.8 | 3.4 ± 0.5 | 15.6 ± 3.9 | 1.60 ± 0.50 |
| command reducer only | 1.054 ± 0.001 | 1 ± 0 | -2.26 ± 0.14 | -10.2 ± 0.7 | 22.5 ± 6.5 | 53.8 ± 5.1 | 15.1 ± 1.5 | 22.0 ± 5.9 | 1.47 ± 0.35 |
| reduced (both stages) | 1.107 ± 0.016 | 1 ± 0 | -2.26 ± 0.05 | -9.7 ± 0.8 | 22.3 ± 9.7 | 56.4 ± 7.0 | 5.9 ± 2.9 | 15.6 ± 3.9 | 2.00 ± 0.54 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S084.png)
