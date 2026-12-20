# Jitter reducer - S067 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S067.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.902 ± 0.082 | 95 ± 19 | -2.97 ± 0.47 | -18.0 ± 0.1 | 18.2 ± 15.5 | 21.8 ± 4.5 | 6.8 ± 3.9 | 2.0 ± 0.5 | 1.42 ± 0.64 |
| decision filter only | 0.902 ± 0.092 | 79 ± 16 | -2.67 ± 0.06 | -17.8 ± 0.0 | 17.8 ± 15.5 | 21.6 ± 6.7 | 4.9 ± 2.9 | 1.5 | 1.35 ± 1.35 |
| command reducer only | 0.877 ± 0.070 | 1 ± 0 | -1.96 ± 0.24 | -8.9 ± 0.3 | 16.5 ± 15.0 | 20.5 ± 4.6 | 4.9 ± 2.0 | 1.2 ± 0.2 | 1.59 ± 1.57 |
| reduced (both stages) | 0.885 ± 0.083 | 1 ± 0 | -1.89 ± 0.14 | -8.8 ± 0.2 | 16.2 ± 14.7 | 19.7 ± 6.9 | 3.9 ± 2.0 | 1.2 ± 0.2 | 1.75 ± 1.41 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S067.png)
