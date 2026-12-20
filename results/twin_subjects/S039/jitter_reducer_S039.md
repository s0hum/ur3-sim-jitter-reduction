# Jitter reducer - S039 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S039.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.019 ± 0.093 | 188 ± 11 | -2.59 ± 0.17 | -17.8 ± 0.1 | 33.3 ± 0.9 | 41.1 ± 7.1 | 9.8 ± 1.0 | 31.7 ± 2.9 | 1.54 ± 0.06 |
| decision filter only | 1.002 ± 0.088 | 145 ± 13 | -2.69 ± 0.28 | -17.5 ± 0.2 | 32.8 ± 0.2 | 36.4 ± 5.8 | 5.4 ± 2.4 | 20.5 ± 2.9 | 1.79 ± 0.01 |
| command reducer only | 0.973 ± 0.087 | 3 ± 0 | -2.61 ± 0.02 | -12.4 ± 0.4 | 30.5 ± 1.5 | 36.6 ± 5.7 | 19.5 ± 1.0 | 26.3 ± 1.0 | 1.69 ± 0.06 |
| reduced (both stages) | 0.977 ± 0.080 | 3 ± 0 | -2.39 ± 0.12 | -10.7 ± 0.6 | 30.7 ± 0.3 | 34.2 ± 4.4 | 11.2 ± 1.5 | 20.5 ± 2.9 | 2.01 ± 0.01 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S039.png)
