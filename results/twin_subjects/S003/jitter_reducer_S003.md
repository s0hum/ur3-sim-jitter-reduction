# Jitter reducer - S003 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S003.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.141 ± 0.038 | 194 ± 1 | -2.50 ± 0.08 | -18.0 | 34.5 ± 28.2 | 61.5 ± 24.3 | 2.4 ± 1.4 | 28.3 ± 2.9 | 0.71 ± 0.04 |
| decision filter only | 1.183 ± 0.003 | 125 ± 15 | -2.44 ± 0.01 | -17.4 ± 0.1 | 26.1 ± 26.1 | 67.1 ± 19.9 | 0.9 ± 0.9 | 11.0 ± 1.9 | 1.43 |
| command reducer only | 1.105 ± 0.030 | 4 ± 0 | -2.69 ± 0.03 | -13.4 ± 0.4 | 30.9 ± 24.8 | 57.3 ± 23.0 | 19.4 ± 2.4 | 23.3 ± 5.5 | 1.10 ± 0.14 |
| reduced (both stages) | 1.173 ± 0.008 | 2 ± 0 | -2.62 ± 0.10 | -7.8 ± 5.4 | 23.7 ± 23.7 | 65.5 ± 18.9 | 9.4 ± 0.9 | 11.0 ± 1.9 | 1.44 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S003.png)
