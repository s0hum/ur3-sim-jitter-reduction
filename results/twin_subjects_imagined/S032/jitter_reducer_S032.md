# Jitter reducer - S032 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S032.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.863 ± 0.007 | 149 ± 9 | -2.47 ± 0.06 | -17.8 ± 0.0 | 15.4 ± 0.6 | 40.0 ± 3.6 | 2.8 ± 0.9 | 20.2 ± 1.9 | 1.58 ± 0.78 |
| decision filter only | 0.847 ± 0.005 | 139 ± 13 | -2.68 ± 0.12 | -18.2 ± 0.1 | 13.7 ± 1.5 | 36.7 ± 5.3 | 1.9 | 17.0 ± 2.6 | 1.76 ± 0.66 |
| command reducer only | 0.861 ± 0.009 | 2 ± 0 | -2.03 ± 0.04 | -10.8 ± 0.5 | 11.4 ± 0.5 | 33.9 ± 1.2 | 3.3 ± 1.4 | 11.3 ± 2.2 | 2.23 ± 0.63 |
| reduced (both stages) | 0.843 ± 0.000 | 2 ± 0 | -2.10 ± 0.01 | -10.7 ± 0.4 | 9.8 ± 2.1 | 29.9 ± 2.8 | 3.3 ± 1.4 | 9.8 ± 2.6 | 2.93 ± 0.07 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S032.png)
