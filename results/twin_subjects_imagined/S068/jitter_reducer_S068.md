# Jitter reducer - S068 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S068.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.014 ± 0.023 | 177 ± 33 | -2.64 ± 0.04 | -18.1 ± 0.1 | 30.9 ± 2.7 | 36.1 ± 2.8 | 6.8 ± 2.9 | 26.6 ± 13.4 | 0.98 ± 0.57 |
| decision filter only | 1.003 ± 0.049 | 90 ± 23 | -2.47 ± 0.00 | -17.5 ± 0.0 | 23.5 ± 2.8 | 24.5 ± 5.2 | 3.9 ± 1.0 | 7.1 ± 5.1 | 1.69 ± 0.19 |
| command reducer only | 0.956 ± 0.055 | 2 ± 0 | -2.25 ± 0.04 | -8.2 ± 3.1 | 26.8 ± 3.6 | 28.9 ± 0.1 | 10.2 ± 2.4 | 11.2 ± 7.8 | 1.24 ± 0.56 |
| reduced (both stages) | 0.994 ± 0.056 | 1 ± 0 | -2.09 ± 0.12 | -4.5 ± 5.4 | 21.7 ± 2.7 | 22.9 ± 6.0 | 6.3 ± 3.4 | 7.1 ± 5.1 | 2.05 ± 0.23 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S068.png)
