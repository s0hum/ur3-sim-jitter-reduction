# Jitter reducer - S049 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S049.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.953 ± 0.110 | 139 ± 2 | -2.67 ± 0.01 | -17.8 ± 0.0 | 19.1 ± 17.1 | 44.2 ± 28.1 | 8.3 ± 2.4 | 13.7 ± 2.4 | 2.21 ± 0.75 |
| decision filter only | 0.939 ± 0.116 | 125 ± 2 | -2.84 ± 0.04 | -17.9 ± 0.0 | 18.3 ± 16.7 | 41.0 ± 28.1 | 8.8 ± 2.9 | 10.2 ± 3.4 | 2.11 ± 0.65 |
| command reducer only | 0.927 ± 0.107 | 1 ± 0 | -2.31 ± 0.09 | -10.1 ± 0.8 | 16.5 ± 15.5 | 39.6 ± 25.8 | 9.3 ± 0.5 | 9.8 ± 4.4 | 1.96 ± 0.18 |
| reduced (both stages) | 0.920 ± 0.113 | 1 ± 0 | -2.32 ± 0.09 | -10.0 ± 0.7 | 15.9 ± 14.9 | 37.6 ± 25.8 | 9.8 | 8.3 ± 2.9 | 1.96 ± 0.18 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S049.png)
