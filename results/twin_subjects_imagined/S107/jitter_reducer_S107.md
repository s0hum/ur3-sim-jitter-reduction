# Jitter reducer - S107 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S107.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.090 ± 0.019 | 169 ± 11 | -2.96 ± 0.11 | -18.2 ± 0.0 | 24.7 ± 9.8 | 56.4 ± 5.4 | 8.0 ± 1.4 | 23.5 ± 3.4 | 0.84 ± 0.84 |
| decision filter only | 1.041 ± 0.017 | 96 ± 6 | -2.62 ± 0.08 | -17.6 ± 0.0 | 23.8 ± 9.7 | 44.1 ± 9.9 | 5.7 | 8.4 ± 2.2 | 0.38 ± 0.38 |
| command reducer only | 1.026 ± 0.036 | 1 ± 0 | -2.70 ± 0.08 | -9.3 ± 0.2 | 22.3 ± 9.1 | 51.2 ± 8.0 | 17.0 | 17.8 ± 2.9 | 0.08 ± 0.08 |
| reduced (both stages) | 1.025 ± 0.019 | 1 ± 0 | -2.60 ± 0.58 | -6.7 ± 0.6 | 23.3 ± 9.1 | 44.7 ± 9.3 | 8.5 ± 0.9 | 8.2 ± 2.4 | 0.21 ± 0.21 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S107.png)
