# Jitter reducer - S101 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S101.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 6}`
- command reducer: gate 0.2 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.141 ± 0.010 | 219 ± 5 | -2.94 ± 0.21 | -18.3 ± 0.1 | 20.7 ± 14.2 | 65.1 ± 18.3 | 9.9 ± 3.3 | 31.4 ± 2.6 | 1.17 ± 0.64 |
| decision filter only | 1.121 ± 0.018 | 114 ± 2 | -2.67 ± 0.04 | -17.7 ± 0.2 | 15.9 ± 13.0 | 59.1 ± 22.4 | 2.8 ± 0.9 | 8.9 ± 0.2 | 0.68 ± 0.33 |
| command reducer only | 1.063 ± 0.008 | 2 ± 0 | -2.91 ± 0.12 | -12.5 ± 0.4 | 17.1 ± 10.4 | 55.5 ± 16.3 | 25.0 ± 4.3 | 20.2 ± 1.9 | 0.53 ± 0.47 |
| reduced (both stages) | 1.094 ± 0.022 | 1 ± 0 | -2.50 ± 0.06 | -7.8 ± 1.1 | 15.2 ± 12.3 | 55.5 ± 21.3 | 9.0 ± 1.4 | 8.9 ± 0.2 | 0.80 ± 0.70 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S101.png)
