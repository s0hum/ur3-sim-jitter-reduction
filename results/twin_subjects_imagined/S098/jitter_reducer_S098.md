# Jitter reducer - S098 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S098.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.106 ± 0.027 | 202 ± 5 | -2.58 ± 0.04 | -17.8 ± 0.2 | 24.0 ± 1.2 | 66.1 ± 0.5 | 6.3 ± 0.5 | 36.6 | 0.00 |
| decision filter only | 1.059 ± 0.014 | 173 ± 7 | -2.83 ± 0.20 | -18.2 ± 0.0 | 24.3 ± 1.4 | 59.5 ± 2.0 | 15.1 ± 0.5 | 25.9 ± 0.5 | 0.00 |
| command reducer only | 1.030 ± 0.035 | 2 ± 0 | -2.46 ± 0.01 | -10.6 ± 0.3 | 23.7 ± 3.4 | 58.6 ± 1.3 | 18.0 ± 0.5 | 24.4 ± 1.5 | 0.15 ± 0.15 |
| reduced (both stages) | 0.998 ± 0.021 | 2 ± 0 | -2.42 ± 0.01 | -10.7 ± 0.2 | 23.7 ± 2.9 | 54.5 ± 0.1 | 19.0 ± 0.5 | 19.3 ± 0.2 | 0.15 ± 0.15 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S098.png)
