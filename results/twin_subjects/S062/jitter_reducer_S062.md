# Jitter reducer - S062 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S062.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.010 ± 0.089 | 161 ± 14 | -2.57 ± 0.12 | -17.5 ± 0.0 | 27.4 ± 24.6 | 54.9 ± 28.2 | 5.4 ± 1.5 | 19.5 ± 5.4 | 1.25 ± 0.47 |
| decision filter only | 0.994 ± 0.082 | 146 ± 6 | -2.63 ± 0.17 | -17.6 ± 0.1 | 26.4 ± 24.4 | 51.1 ± 26.8 | 5.9 ± 1.0 | 16.1 ± 2.9 | 1.50 ± 0.35 |
| command reducer only | 0.977 ± 0.063 | 2 ± 0 | -2.26 ± 0.02 | -11.3 ± 0.5 | 23.2 ± 21.1 | 47.7 ± 22.3 | 8.8 | 16.1 ± 2.9 | 1.77 ± 0.30 |
| reduced (both stages) | 0.970 ± 0.062 | 2 ± 0 | -2.23 ± 0.02 | -11.2 ± 0.5 | 22.4 ± 20.3 | 43.8 ± 22.0 | 8.8 ± 1.0 | 12.9 ± 3.2 | 1.82 ± 0.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S062.png)
