# Jitter reducer - S044 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S044.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.063 ± 0.007 | 178 ± 4 | -2.48 ± 0.02 | -17.8 ± 0.0 | 39.5 ± 9.5 | 50.9 ± 12.0 | 8.8 ± 3.9 | 29.0 ± 4.1 | 0.82 ± 0.23 |
| decision filter only | 1.054 ± 0.004 | 139 | -2.50 ± 0.02 | -17.7 ± 0.0 | 36.8 ± 9.7 | 45.1 ± 9.8 | 6.8 ± 2.0 | 18.0 ± 1.5 | 0.49 ± 0.21 |
| command reducer only | 1.020 ± 0.008 | 2 ± 0 | -2.33 ± 0.00 | -10.3 ± 0.8 | 35.9 ± 8.0 | 46.7 ± 12.1 | 14.6 ± 1.0 | 19.8 ± 2.7 | 1.12 ± 0.16 |
| reduced (both stages) | 1.029 ± 0.003 | 1 ± 0 | -2.30 ± 0.05 | -9.8 ± 0.6 | 33.7 ± 8.5 | 42.8 ± 8.3 | 10.2 ± 0.5 | 16.1 ± 0.5 | 0.76 ± 0.16 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S044.png)
