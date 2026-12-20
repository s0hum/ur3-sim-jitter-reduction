# Jitter reducer - S094 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S094.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.845 ± 0.081 | 141 ± 2 | -2.49 ± 0.01 | -17.6 ± 0.1 | 42.9 ± 4.3 | 29.4 ± 7.3 | 4.9 ± 1.0 | 18.3 ± 0.2 | 1.73 ± 0.17 |
| decision filter only | 0.828 ± 0.072 | 123 ± 2 | -2.74 ± 0.19 | -18.3 ± 0.4 | 38.7 ± 3.5 | 24.1 ± 4.8 | 9.3 ± 2.4 | 13.7 ± 1.5 | 1.83 ± 0.27 |
| command reducer only | 0.830 ± 0.075 | 1 ± 0 | -2.20 ± 0.07 | -9.6 ± 0.1 | 37.2 ± 2.3 | 26.3 ± 6.2 | 6.3 ± 2.4 | 13.4 ± 1.2 | 2.05 ± 0.17 |
| reduced (both stages) | 0.820 ± 0.065 | 1 ± 0 | -2.14 ± 0.07 | -9.5 ± 0.0 | 33.8 ± 1.5 | 23.0 ± 4.0 | 8.8 ± 2.9 | 12.0 ± 0.7 | 1.58 ± 0.80 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S094.png)
