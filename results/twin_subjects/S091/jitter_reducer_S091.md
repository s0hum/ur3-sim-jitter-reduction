# Jitter reducer - S091 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S091.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.986 ± 0.182 | 185 ± 16 | -2.60 ± 0.09 | -18.0 ± 0.3 | 32.6 ± 25.6 | 55.8 ± 31.0 | 9.3 ± 0.5 | 32.4 ± 5.6 | 1.12 ± 0.12 |
| decision filter only | 0.994 ± 0.192 | 138 ± 6 | -2.43 ± 0.00 | -17.4 ± 0.1 | 29.7 ± 26.4 | 54.4 ± 34.0 | 2.9 ± 2.0 | 18.8 ± 0.7 | 1.92 ± 0.94 |
| command reducer only | 0.941 ± 0.180 | 2 ± 0 | -2.33 ± 0.14 | -10.4 ± 0.1 | 28.7 ± 24.2 | 50.6 ± 29.4 | 15.1 ± 2.4 | 22.4 ± 2.4 | 1.70 ± 0.24 |
| reduced (both stages) | 0.978 ± 0.187 | 1 ± 0 | -2.31 ± 0.10 | -9.6 ± 0.4 | 26.3 ± 24.3 | 52.4 ± 32.2 | 9.8 ± 2.0 | 17.6 ± 1.0 | 2.00 ± 0.70 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S091.png)
