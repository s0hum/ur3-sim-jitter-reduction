# Jitter reducer - S081 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S081.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.102 ± 0.011 | 244 ± 11 | -2.44 ± 0.01 | -17.7 | 41.6 ± 1.6 | 57.8 ± 2.3 | 1.5 ± 0.5 | 56.1 ± 2.9 | 0.41 ± 0.35 |
| decision filter only | 1.133 ± 0.016 | 94 ± 0 | -2.43 ± 0.00 | -17.3 | 32.3 ± 4.1 | 57.3 ± 2.3 | 1.0 | 8.0 ± 0.2 | 1.15 ± 0.05 |
| command reducer only | 1.030 ± 0.027 | 1 ± 0 | -2.39 ± 0.01 | -10.6 ± 0.5 | 36.8 ± 0.1 | 52.8 ± 1.4 | 13.2 ± 5.4 | 29.0 ± 3.7 | 0.99 ± 0.63 |
| reduced (both stages) | 1.144 ± 0.013 | 1 ± 0 | -2.31 ± 0.05 | -1.2 ± 1.3 | 26.2 ± 4.0 | 61.3 ± 2.0 | 3.9 ± 1.0 | 8.0 ± 0.2 | 1.99 ± 0.05 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S081.png)
