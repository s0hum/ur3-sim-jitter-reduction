# Jitter reducer - S096 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S096.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.166 ± 0.020 | 199 ± 2 | -2.69 ± 0.13 | -18.3 ± 0.1 | 23.0 ± 5.6 | 68.2 ± 8.0 | 9.4 ± 0.9 | 37.7 ± 0.2 | 0.57 ± 0.52 |
| decision filter only | 1.178 ± 0.079 | 103 ± 10 | -2.42 ± 0.00 | -17.4 ± 0.1 | 22.8 ± 13.3 | 69.6 ± 17.6 | 1.4 ± 1.4 | 9.8 ± 2.6 | 0.79 ± 0.79 |
| command reducer only | 1.091 ± 0.018 | 0 ± 0 | -2.36 ± 0.09 | -7.8 ± 0.4 | 17.8 ± 6.7 | 66.2 ± 5.4 | 13.7 ± 1.4 | 17.8 | 1.14 ± 1.09 |
| reduced (both stages) | 1.148 ± 0.065 | 0 ± 0 | -2.20 ± 0.03 | -5.9 ± 1.2 | 18.5 ± 12.4 | 67.5 ± 17.1 | 4.3 ± 0.5 | 9.8 ± 2.6 | 1.07 ± 0.55 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S096.png)
