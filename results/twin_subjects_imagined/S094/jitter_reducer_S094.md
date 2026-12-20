# Jitter reducer - S094 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S094.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.968 ± 0.124 | 168 ± 16 | -2.63 ± 0.16 | -17.6 ± 0.1 | 43.0 ± 7.6 | 42.0 ± 17.9 | 9.3 ± 3.4 | 30.0 ± 4.6 | 1.41 ± 0.25 |
| decision filter only | 0.969 ± 0.123 | 135 ± 13 | -2.58 ± 0.07 | -17.7 ± 0.1 | 42.4 ± 7.9 | 41.0 ± 18.2 | 8.3 ± 1.5 | 19.5 ± 2.9 | 1.60 ± 0.07 |
| command reducer only | 0.925 ± 0.109 | 1 ± 0 | -2.25 ± 0.12 | -9.2 ± 0.4 | 36.3 ± 7.5 | 40.1 ± 15.0 | 10.7 ± 1.0 | 20.5 ± 2.9 | 1.64 ± 0.22 |
| reduced (both stages) | 0.942 ± 0.111 | 1 ± 0 | -2.24 ± 0.17 | -9.0 ± 0.5 | 37.5 ± 7.0 | 40.4 ± 15.6 | 9.8 ± 1.0 | 17.1 ± 2.9 | 1.72 ± 0.20 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S094.png)
