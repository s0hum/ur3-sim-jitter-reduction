# Jitter reducer - S079 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S079.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.022 ± 0.164 | 140 ± 16 | -2.62 ± 0.19 | -18.3 ± 0.2 | 23.3 ± 19.4 | 63.0 ± 32.0 | 8.0 ± 4.3 | 17.3 ± 3.4 | 1.46 ± 0.29 |
| decision filter only | 0.999 ± 0.181 | 119 ± 14 | -2.77 ± 0.04 | -18.4 ± 0.1 | 20.4 ± 19.2 | 58.9 ± 33.4 | 9.9 ± 5.2 | 12.0 ± 4.8 | 1.43 ± 0.38 |
| command reducer only | 0.974 ± 0.180 | 1 ± 0 | -2.31 ± 0.16 | -1.3 ± 7.4 | 21.9 ± 19.4 | 59.4 ± 30.3 | 8.0 ± 5.2 | 13.2 ± 4.1 | 1.82 ± 0.54 |
| reduced (both stages) | 0.961 ± 0.192 | 1 ± 0 | -2.28 ± 0.18 | -1.3 ± 7.3 | 19.4 ± 18.7 | 55.5 ± 32.4 | 8.5 ± 3.8 | 9.8 ± 4.1 | 2.31 ± 0.95 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S079.png)
