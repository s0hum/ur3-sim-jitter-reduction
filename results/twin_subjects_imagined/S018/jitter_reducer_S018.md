# Jitter reducer - S018 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S018.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.022 ± 0.107 | 188 ± 23 | -3.03 ± 0.25 | -18.4 ± 0.1 | 13.1 ± 12.6 | 51.1 ± 28.7 | 16.6 ± 4.9 | 20.7 ± 7.1 | 2.65 ± 1.15 |
| decision filter only | 0.972 ± 0.148 | 85 ± 32 | -2.43 ± 0.21 | -17.4 ± 0.0 | 3.9 ± 3.9 | 41.2 ± 34.2 | 2.4 ± 0.5 | 5.4 ± 4.4 | 1.85 |
| command reducer only | 0.950 ± 0.121 | 1 ± 0 | -2.42 ± 0.02 | -10.4 ± 1.0 | 10.4 ± 10.4 | 40.7 ± 28.0 | 13.2 ± 5.4 | 12.2 ± 5.4 | 2.14 |
| reduced (both stages) | 0.943 ± 0.143 | 1 ± 0 | -2.36 ± 0.36 | -7.5 ± 0.8 | 3.0 ± 3.0 | 38.0 ± 35.1 | 7.8 ± 5.9 | 5.4 ± 4.4 | 2.34 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S018.png)
