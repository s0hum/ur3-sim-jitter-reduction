# Jitter reducer - S070 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S070.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.045 ± 0.123 | 186 ± 16 | -2.53 ± 0.09 | -17.6 ± 0.3 | 32.0 ± 28.7 | 53.6 ± 30.1 | 5.9 ± 1.0 | 29.3 ± 3.4 | 1.56 ± 0.27 |
| decision filter only | 1.062 ± 0.101 | 139 ± 14 | -2.48 ± 0.06 | -17.4 ± 0.2 | 28.0 ± 27.2 | 52.6 ± 30.2 | 2.0 ± 2.0 | 15.1 ± 2.9 | 2.01 ± 0.25 |
| command reducer only | 1.011 ± 0.105 | 3 ± 0 | -2.42 ± 0.13 | -12.1 ± 0.8 | 29.2 ± 26.0 | 50.0 ± 27.3 | 18.5 ± 5.9 | 25.1 ± 4.1 | 2.12 ± 0.00 |
| reduced (both stages) | 1.051 ± 0.080 | 2 ± 0 | -2.36 ± 0.07 | -10.1 ± 2.8 | 25.0 ± 24.2 | 50.0 ± 27.7 | 7.8 ± 3.9 | 14.6 ± 3.4 | 2.29 ± 0.31 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S070.png)
