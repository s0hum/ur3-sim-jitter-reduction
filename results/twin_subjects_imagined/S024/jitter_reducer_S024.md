# Jitter reducer - S024 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S024.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.983 ± 0.058 | 142 ± 23 | -2.58 ± 0.17 | -17.9 ± 0.1 | 13.9 ± 9.2 | 49.6 ± 20.7 | 6.8 ± 1.0 | 15.4 ± 5.1 | 1.71 ± 0.17 |
| decision filter only | 0.974 ± 0.059 | 112 ± 12 | -2.67 ± 0.17 | -17.8 ± 0.0 | 11.1 ± 7.7 | 44.4 ± 22.0 | 4.9 ± 2.0 | 9.0 ± 2.7 | 2.23 ± 0.30 |
| command reducer only | 0.940 ± 0.078 | 2 ± 0 | -2.10 ± 0.01 | -9.2 ± 1.5 | 11.7 ± 7.6 | 43.4 ± 23.3 | 7.8 ± 1.0 | 10.0 ± 1.7 | 1.93 ± 0.07 |
| reduced (both stages) | 0.950 ± 0.066 | 1 ± 0 | -2.03 ± 0.08 | -7.7 ± 2.3 | 9.3 ± 6.4 | 40.4 ± 22.9 | 7.3 ± 0.5 | 6.6 ± 1.2 | 2.57 ± 0.29 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S024.png)
