# Jitter reducer - S095 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S095.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.173 ± 0.008 | 188 ± 9 | -2.51 ± 0.08 | -17.9 ± 0.1 | 39.6 ± 13.1 | 54.9 ± 9.3 | 7.1 ± 2.4 | 27.1 ± 2.6 | 0.10 ± 0.10 |
| decision filter only | 1.160 ± 0.002 | 126 ± 9 | -2.47 ± 0.05 | -17.7 ± 0.1 | 39.3 ± 14.5 | 54.0 ± 8.2 | 5.7 ± 1.9 | 12.0 ± 0.5 | 0.43 ± 0.43 |
| command reducer only | 1.113 ± 0.008 | 2 ± 0 | -2.45 ± 0.08 | -9.6 ± 0.3 | 35.4 ± 11.4 | 49.6 ± 10.2 | 14.2 ± 3.8 | 16.1 ± 0.7 | 0.26 ± 0.26 |
| reduced (both stages) | 1.127 ± 0.001 | 1 ± 0 | -2.37 ± 0.09 | -2.9 ± 6.2 | 37.2 ± 14.3 | 51.3 ± 8.8 | 8.5 ± 3.8 | 11.0 ± 0.5 | 0.59 ± 0.59 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S095.png)
