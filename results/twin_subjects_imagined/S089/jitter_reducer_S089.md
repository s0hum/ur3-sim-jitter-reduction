# Jitter reducer - S089 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S089.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 4}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.087 ± 0.054 | 203 ± 2 | -2.73 ± 0.26 | -17.9 ± 0.0 | 29.6 ± 9.7 | 58.9 ± 13.8 | 10.9 ± 1.0 | 36.3 ± 2.2 | 0.84 ± 0.84 |
| decision filter only | 1.064 ± 0.061 | 122 ± 3 | -2.45 ± 0.01 | -17.4 ± 0.1 | 26.9 ± 15.1 | 46.1 ± 13.7 | 2.0 ± 2.0 | 12.7 ± 1.5 | 1.50 ± 1.46 |
| command reducer only | 1.026 ± 0.055 | 4 ± 0 | -2.57 ± 0.08 | -12.2 ± 0.3 | 28.3 ± 10.6 | 52.6 ± 13.4 | 18.3 ± 6.4 | 31.7 ± 1.5 | 1.12 ± 1.07 |
| reduced (both stages) | 1.052 ± 0.062 | 2 ± 0 | -2.34 ± 0.10 | -10.4 ± 0.2 | 25.1 ± 14.8 | 42.1 ± 12.9 | 4.9 ± 2.0 | 12.7 ± 1.5 | 1.90 ± 1.50 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S089.png)
