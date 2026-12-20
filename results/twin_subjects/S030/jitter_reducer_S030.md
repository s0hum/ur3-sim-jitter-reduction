# Jitter reducer - S030 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S030.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.1 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.046 ± 0.079 | 189 ± 28 | -2.43 ± 0.01 | -17.5 ± 0.0 | 38.4 ± 14.3 | 48.0 ± 21.1 | 5.8 | 34.1 ± 13.8 | 0.72 ± 0.09 |
| decision filter only | 1.062 ± 0.071 | 84 ± 10 | -2.71 ± 0.06 | -17.4 ± 0.0 | 24.1 ± 12.0 | 40.4 ± 18.8 | 0.5 ± 0.5 | 5.6 ± 2.2 | 1.56 ± 0.37 |
| command reducer only | 0.977 ± 0.057 | 1 ± 0 | -2.43 ± 0.09 | -8.2 ± 1.0 | 30.4 ± 13.0 | 39.5 ± 16.9 | 9.1 ± 2.4 | 15.5 ± 6.8 | 1.62 ± 0.44 |
| reduced (both stages) | 1.062 ± 0.051 | 1 ± 0 | -2.40 ± 0.06 | -6.3 ± 1.3 | 19.7 ± 9.9 | 39.5 ± 17.0 | 3.4 ± 0.5 | 5.6 ± 2.2 | 1.75 ± 0.41 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S030.png)
