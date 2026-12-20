# Jitter reducer - S022 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S022.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.891 ± 0.030 | 155 ± 12 | -2.43 ± 0.00 | -17.4 ± 0.0 | 36.9 ± 5.4 | 31.8 ± 6.0 | 0.0 | 23.0 ± 3.4 | 1.71 ± 0.25 |
| decision filter only | 0.877 ± 0.024 | 143 ± 4 | -2.48 ± 0.04 | -17.6 ± 0.1 | 35.6 ± 5.5 | 28.8 ± 5.0 | 2.8 ± 2.8 | 19.9 ± 0.7 | 1.83 ± 0.37 |
| command reducer only | 0.871 ± 0.019 | 3 ± 0 | -2.22 ± 0.04 | -11.2 ± 0.4 | 33.0 ± 4.5 | 28.7 ± 4.1 | 4.3 ± 1.4 | 20.9 ± 2.2 | 1.94 ± 0.26 |
| reduced (both stages) | 0.864 ± 0.017 | 3 ± 0 | -2.24 ± 0.02 | -10.9 ± 0.1 | 31.8 ± 4.4 | 26.7 ± 3.9 | 6.6 ± 2.8 | 19.4 ± 1.2 | 2.05 ± 0.37 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S022.png)
