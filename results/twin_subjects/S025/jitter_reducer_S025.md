# Jitter reducer - S025 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S025.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.064 ± 0.075 | 184 ± 7 | -2.43 ± 0.01 | -17.6 ± 0.0 | 24.1 ± 5.9 | 59.6 ± 7.2 | 9.8 ± 1.0 | 31.5 ± 0.7 | 1.42 ± 0.66 |
| decision filter only | 1.024 ± 0.052 | 118 ± 2 | -2.65 ± 0.11 | -17.9 ± 0.1 | 16.3 ± 7.1 | 47.3 ± 5.6 | 6.3 ± 0.5 | 13.7 ± 1.0 | 1.84 ± 0.51 |
| command reducer only | 1.025 ± 0.064 | 3 ± 0 | -2.40 ± 0.01 | -12.2 ± 0.5 | 21.5 ± 6.6 | 54.2 ± 6.1 | 16.1 ± 3.4 | 27.6 ± 0.2 | 1.59 ± 0.61 |
| reduced (both stages) | 1.009 ± 0.038 | 2 ± 0 | -2.31 ± 0.05 | -10.8 ± 0.3 | 15.0 ± 6.4 | 45.3 ± 4.9 | 8.8 | 13.7 ± 1.0 | 1.48 ± 1.10 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S025.png)
