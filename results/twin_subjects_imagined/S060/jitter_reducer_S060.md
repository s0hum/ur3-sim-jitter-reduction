# Jitter reducer - S060 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S060.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.938 ± 0.039 | 159 ± 3 | -2.71 ± 0.15 | -18.1 ± 0.0 | 33.3 ± 15.9 | 36.8 ± 12.9 | 12.2 ± 3.4 | 21.5 ± 2.9 | 0.96 ± 0.10 |
| decision filter only | 0.914 ± 0.020 | 118 ± 12 | -3.05 ± 0.35 | -17.9 ± 0.1 | 29.7 ± 15.7 | 31.3 ± 11.5 | 8.3 ± 0.5 | 12.0 ± 1.7 | 1.54 ± 0.04 |
| command reducer only | 0.902 ± 0.033 | 3 ± 0 | -2.47 ± 0.19 | -10.5 ± 1.0 | 32.2 ± 14.4 | 34.0 ± 12.0 | 18.0 ± 1.5 | 20.0 ± 2.0 | 1.35 ± 0.17 |
| reduced (both stages) | 0.898 ± 0.021 | 2 ± 0 | -2.60 ± 0.29 | -10.1 ± 0.8 | 28.3 ± 14.7 | 29.9 ± 10.9 | 9.8 ± 1.0 | 11.0 ± 0.7 | 1.46 ± 0.34 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S060.png)
