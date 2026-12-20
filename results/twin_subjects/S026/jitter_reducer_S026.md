# Jitter reducer - S026 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S026.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.024 ± 0.021 | 171 ± 13 | -2.63 ± 0.19 | -17.6 ± 0.0 | 16.8 ± 7.8 | 61.2 ± 3.8 | 5.4 ± 1.5 | 27.3 ± 5.9 | 1.86 ± 0.30 |
| decision filter only | 1.003 ± 0.024 | 136 ± 12 | -2.57 ± 0.01 | -18.0 ± 0.1 | 14.8 ± 6.5 | 56.3 ± 3.7 | 11.2 ± 1.5 | 16.6 ± 3.4 | 1.69 ± 0.48 |
| command reducer only | 0.972 ± 0.014 | 2 ± 0 | -2.22 ± 0.02 | -9.5 ± 0.9 | 15.3 ± 7.2 | 53.8 ± 4.4 | 11.7 ± 2.0 | 17.8 ± 2.2 | 1.60 ± 0.88 |
| reduced (both stages) | 0.972 ± 0.018 | 1 ± 0 | -2.20 ± 0.04 | -9.3 ± 0.6 | 13.8 ± 6.6 | 51.6 ± 3.7 | 10.2 ± 1.5 | 14.4 ± 2.7 | 1.73 ± 0.75 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S026.png)
