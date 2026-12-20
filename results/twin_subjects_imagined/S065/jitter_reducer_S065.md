# Jitter reducer - S065 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S065.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.031 ± 0.091 | 193 ± 9 | -2.59 ± 0.01 | -17.9 ± 0.0 | 27.3 ± 21.5 | 52.0 ± 23.2 | 6.6 ± 1.9 | 30.7 ± 2.9 | 1.56 ± 0.90 |
| decision filter only | 1.035 ± 0.104 | 151 ± 12 | -2.49 ± 0.01 | -17.6 ± 0.1 | 27.0 ± 23.1 | 49.6 ± 26.6 | 3.3 ± 0.5 | 19.2 ± 2.4 | 1.25 ± 0.04 |
| command reducer only | 0.951 ± 0.090 | 1 ± 0 | -2.28 ± 0.15 | -9.8 ± 0.4 | 24.2 ± 20.3 | 42.4 ± 21.3 | 17.5 ± 1.4 | 18.7 ± 3.4 | 1.12 ± 0.26 |
| reduced (both stages) | 0.985 ± 0.096 | 1 ± 0 | -2.19 ± 0.06 | -9.5 ± 0.5 | 24.2 ± 21.0 | 43.2 ± 23.9 | 12.8 ± 3.3 | 17.5 ± 3.1 | 1.56 ± 0.06 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S065.png)
