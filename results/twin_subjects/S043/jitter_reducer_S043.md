# Jitter reducer - S043 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S043.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.986 ± 0.051 | 193 ± 17 | -2.43 ± 0.02 | -17.5 ± 0.2 | 38.2 ± 8.5 | 46.5 ± 7.8 | 6.8 ± 2.0 | 36.3 ± 3.2 | 0.68 ± 0.05 |
| decision filter only | 0.985 ± 0.051 | 192 ± 17 | -2.49 ± 0.06 | -17.6 ± 0.1 | 37.6 ± 8.7 | 45.9 ± 7.2 | 6.8 ± 2.0 | 35.6 ± 2.9 | 0.67 ± 0.03 |
| command reducer only | 0.956 ± 0.058 | 3 ± 0 | -2.29 ± 0.03 | -11.5 ± 0.5 | 34.7 ± 7.5 | 40.3 ± 8.8 | 9.8 ± 1.0 | 20.7 ± 0.2 | 1.15 ± 0.02 |
| reduced (both stages) | 0.956 ± 0.060 | 3 ± 0 | -2.30 ± 0.04 | -11.5 ± 0.6 | 34.1 ± 8.1 | 39.9 ± 8.4 | 9.8 ± 1.0 | 20.7 ± 0.2 | 1.11 ± 0.05 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S043.png)
