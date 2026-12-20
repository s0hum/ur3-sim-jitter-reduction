# Jitter reducer - S036 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S036.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.964 ± 0.027 | 150 ± 14 | -2.61 ± 0.04 | -17.8 ± 0.0 | 8.8 ± 2.5 | 58.3 ± 8.3 | 4.9 ± 2.0 | 21.2 ± 5.1 | 1.93 ± 0.17 |
| decision filter only | 0.963 ± 0.020 | 125 ± 7 | -2.49 ± 0.03 | -17.7 ± 0.1 | 6.7 ± 1.7 | 54.7 ± 9.3 | 2.4 ± 1.5 | 15.1 ± 2.0 | 2.23 ± 0.10 |
| command reducer only | 0.923 ± 0.032 | 2 ± 0 | -2.09 ± 0.01 | -10.5 ± 0.2 | 6.2 ± 1.9 | 50.1 ± 10.3 | 8.3 ± 0.5 | 12.4 ± 0.7 | 2.78 ± 0.38 |
| reduced (both stages) | 0.934 ± 0.021 | 1 ± 0 | -2.17 ± 0.07 | -10.1 ± 0.2 | 4.9 ± 0.7 | 49.2 ± 9.7 | 6.3 ± 0.5 | 11.7 ± 0.5 | 2.95 ± 0.33 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S036.png)
