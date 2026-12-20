# Jitter reducer - S075 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S075.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.136 ± 0.028 | 211 ± 3 | -2.48 ± 0.01 | -17.9 ± 0.2 | 7.9 ± 5.1 | 81.6 ± 6.1 | 8.3 ± 1.5 | 35.9 ± 1.7 | 0.90 ± 0.90 |
| decision filter only | 1.111 ± 0.031 | 186 ± 11 | -2.66 ± 0.08 | -18.2 ± 0.0 | 6.4 ± 3.7 | 77.8 ± 7.1 | 12.7 ± 1.0 | 26.1 ± 1.7 | 0.90 ± 0.90 |
| command reducer only | 1.058 ± 0.021 | 2 ± 0 | -2.42 ± 0.03 | -11.6 ± 0.6 | 7.7 ± 3.7 | 70.7 ± 1.6 | 22.4 ± 2.9 | 21.5 ± 1.5 | 1.04 ± 1.04 |
| reduced (both stages) | 1.047 ± 0.022 | 2 ± 0 | -2.34 ± 0.06 | -11.4 ± 0.6 | 6.3 ± 3.1 | 69.0 ± 3.7 | 20.0 ± 1.5 | 18.5 ± 2.0 | 0.73 ± 0.72 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S075.png)
