# Jitter reducer - S076 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S076.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.199 ± 0.015 | 207 ± 17 | -2.44 ± 0.02 | -19.1 | 19.6 ± 19.6 | 80.0 ± 20.0 | 1.5 ± 0.5 | 33.4 ± 9.5 | 0.00 |
| decision filter only | 1.112 ± 0.093 | 96 ± 13 | -2.61 ± 0.18 | -17.4 ± 0.1 | 19.9 ± 19.9 | 63.8 ± 33.6 | 0.5 ± 0.5 | 6.3 ± 1.5 | 0.00 |
| command reducer only | 1.130 ± 0.026 | 2 ± 0 | -2.41 ± 0.05 | -10.1 ± 2.0 | 17.9 ± 17.9 | 70.9 ± 17.2 | 19.5 ± 1.0 | 20.5 ± 4.4 | 0.22 |
| reduced (both stages) | 1.088 ± 0.098 | 1 ± 0 | -2.45 ± 0.06 | -3.4 ± 1.6 | 20.1 ± 20.1 | 60.0 ± 32.4 | 5.4 ± 0.5 | 6.3 ± 1.5 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S076.png)
