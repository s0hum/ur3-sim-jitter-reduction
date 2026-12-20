# Jitter reducer - S005 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S005.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.094 ± 0.020 | 215 ± 1 | -3.07 ± 0.54 | -18.2 ± 0.1 | 24.3 ± 8.8 | 47.4 ± 7.6 | 10.7 ± 1.0 | 37.6 ± 2.0 | 0.99 ± 0.09 |
| decision filter only | 1.061 ± 0.050 | 88 ± 14 | -2.77 ± 0.07 | -17.5 ± 0.0 | 27.3 ± 5.1 | 37.4 ± 2.6 | 2.0 ± 1.0 | 6.1 ± 0.7 | 0.14 ± 0.14 |
| command reducer only | 1.006 ± 0.024 | 2 ± 0 | -2.55 ± 0.24 | -11.5 ± 0.1 | 22.4 ± 7.5 | 38.4 ± 4.5 | 21.0 ± 2.4 | 21.7 ± 0.7 | 0.37 ± 0.37 |
| reduced (both stages) | 1.050 ± 0.049 | 1 ± 0 | -2.49 ± 0.12 | -3.9 ± 2.6 | 26.1 ± 4.9 | 36.6 ± 2.3 | 4.9 ± 2.9 | 6.1 ± 0.7 | 0.22 ± 0.22 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S005.png)
