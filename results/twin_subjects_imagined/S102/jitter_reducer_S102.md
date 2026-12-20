# Jitter reducer - S102 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S102.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.931 ± 0.030 | 148 ± 22 | -2.50 ± 0.06 | -17.9 ± 0.1 | 17.3 ± 2.0 | 41.8 ± 15.2 | 6.8 ± 3.0 | 20.2 ± 6.2 | 2.09 ± 0.19 |
| decision filter only | 0.945 ± 0.023 | 85 ± 16 | -2.44 ± 0.01 | -17.5 ± 0.2 | 10.5 ± 0.0 | 34.3 ± 13.3 | 2.4 ± 0.5 | 5.1 ± 3.2 | 1.86 ± 0.30 |
| command reducer only | 0.891 ± 0.013 | 2 ± 0 | -2.01 ± 0.18 | -9.9 ± 0.2 | 15.2 ± 2.0 | 34.7 ± 12.4 | 6.8 ± 3.0 | 10.5 ± 4.2 | 2.29 ± 0.09 |
| reduced (both stages) | 0.933 ± 0.021 | 1 ± 0 | -1.96 ± 0.15 | -9.5 ± 0.2 | 9.3 ± 0.3 | 31.0 ± 12.8 | 3.9 ± 1.0 | 5.1 ± 3.2 | 2.18 ± 0.30 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S102.png)
