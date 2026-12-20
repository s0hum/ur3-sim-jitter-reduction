# Jitter reducer - S069 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S069.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.073 ± 0.026 | 175 ± 12 | -2.60 ± 0.04 | -17.7 ± 0.0 | 26.4 ± 17.4 | 48.9 ± 12.1 | 7.3 ± 0.5 | 24.6 ± 8.0 | 1.81 ± 1.29 |
| decision filter only | 1.069 ± 0.023 | 160 ± 3 | -2.61 ± 0.05 | -17.7 ± 0.0 | 25.4 ± 18.1 | 48.2 ± 11.5 | 5.9 ± 1.0 | 19.0 ± 3.9 | 1.68 ± 1.18 |
| command reducer only | 1.043 ± 0.015 | 3 ± 0 | -2.42 ± 0.06 | -12.6 ± 0.2 | 22.8 ± 16.0 | 45.5 ± 10.2 | 16.1 ± 1.5 | 20.7 ± 8.5 | 1.48 ± 1.48 |
| reduced (both stages) | 1.043 ± 0.017 | 3 ± 0 | -2.40 ± 0.10 | -12.2 ± 0.3 | 22.5 ± 16.6 | 44.9 ± 9.6 | 14.1 ± 1.5 | 15.9 ± 4.1 | 1.35 ± 1.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S069.png)
