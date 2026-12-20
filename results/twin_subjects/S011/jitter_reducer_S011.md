# Jitter reducer - S011 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S011.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.1 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.137 ± 0.043 | 191 ± 25 | -2.44 ± 0.01 | -17.5 ± 0.1 | 32.1 ± 4.0 | 51.7 ± 3.9 | 3.9 ± 1.0 | 30.0 ± 12.9 | 1.55 ± 0.45 |
| decision filter only | 1.128 ± 0.047 | 118 ± 26 | -2.51 ± 0.07 | -17.5 ± 0.2 | 29.0 ± 5.4 | 47.4 ± 2.7 | 2.9 | 12.4 ± 7.6 | 0.71 ± 0.21 |
| command reducer only | 1.089 ± 0.056 | 4 ± 0 | -2.37 ± 0.02 | -12.1 ± 0.4 | 29.1 ± 3.6 | 46.0 ± 1.9 | 17.1 ± 0.5 | 22.9 ± 11.7 | 1.06 ± 0.26 |
| reduced (both stages) | 1.115 ± 0.056 | 2 ± 0 | -2.38 ± 0.02 | -7.9 ± 3.1 | 26.9 ± 5.3 | 45.8 ± 2.0 | 7.8 ± 1.0 | 12.4 ± 7.6 | 0.57 ± 0.23 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S011.png)
