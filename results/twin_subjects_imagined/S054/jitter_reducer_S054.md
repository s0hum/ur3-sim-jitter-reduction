# Jitter reducer - S054 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S054.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.991 ± 0.026 | 197 ± 8 | -2.57 ± 0.09 | -17.7 ± 0.1 | 42.7 ± 1.4 | 36.1 ± 0.5 | 11.2 ± 1.5 | 36.6 ± 0.5 | 1.66 |
| decision filter only | 0.972 ± 0.032 | 150 ± 12 | -2.64 ± 0.00 | -17.9 ± 0.0 | 39.9 ± 0.5 | 34.0 ± 1.1 | 7.8 ± 1.0 | 22.2 ± 2.7 | 1.95 ± 0.29 |
| command reducer only | 0.935 ± 0.030 | 2 ± 0 | -2.40 ± 0.11 | -10.7 ± 1.0 | 35.9 ± 1.0 | 33.7 ± 0.5 | 16.6 ± 2.9 | 22.7 ± 2.7 | 1.97 ± 0.05 |
| reduced (both stages) | 0.953 ± 0.035 | 2 ± 0 | -2.37 ± 0.05 | -10.4 ± 0.7 | 34.4 ± 0.7 | 33.1 ± 1.9 | 9.3 ± 3.4 | 17.3 ± 3.2 | 2.18 ± 0.10 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S054.png)
