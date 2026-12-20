# Jitter reducer - S072 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S072.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.977 ± 0.033 | 169 ± 17 | -2.49 ± 0.04 | -17.7 ± 0.2 | 59.3 ± 8.9 | 34.6 ± 4.1 | 7.8 ± 1.0 | 28.5 ± 10.0 | 0.75 ± 0.75 |
| decision filter only | 0.938 ± 0.056 | 136 ± 2 | -2.78 ± 0.18 | -18.3 ± 0.1 | 54.7 ± 6.7 | 27.9 ± 8.4 | 13.1 ± 3.4 | 16.6 ± 0.5 | 1.04 ± 0.74 |
| command reducer only | 0.908 ± 0.032 | 1 ± 0 | -2.42 ± 0.05 | -7.3 ± 1.3 | 55.6 ± 10.3 | 30.2 ± 4.7 | 12.7 ± 2.9 | 14.9 ± 2.2 | 0.06 ± 0.06 |
| reduced (both stages) | 0.895 ± 0.041 | 1 ± 0 | -2.45 ± 0.02 | -7.3 ± 1.4 | 50.6 ± 7.0 | 26.4 ± 7.7 | 14.1 ± 3.4 | 12.7 | 0.13 ± 0.13 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S072.png)
