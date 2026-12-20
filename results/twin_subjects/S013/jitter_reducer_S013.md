# Jitter reducer - S013 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S013.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.156 ± 0.026 | 198 ± 18 | -2.44 ± 0.01 | -17.7 ± 0.4 | 33.9 ± 13.8 | 61.1 ± 10.5 | 3.9 ± 1.0 | 30.7 ± 6.8 | 1.27 ± 1.27 |
| decision filter only | 1.145 ± 0.031 | 195 ± 17 | -2.48 ± 0.02 | -17.9 ± 0.2 | 33.9 ± 13.8 | 58.6 ± 9.3 | 6.8 ± 2.0 | 28.5 ± 6.1 | 1.27 ± 1.27 |
| command reducer only | 1.112 ± 0.021 | 3 ± 0 | -2.41 ± 0.01 | -8.7 ± 3.9 | 33.4 ± 17.0 | 55.6 ± 11.0 | 12.7 ± 2.0 | 18.3 ± 4.6 | 1.42 ± 1.42 |
| reduced (both stages) | 1.102 ± 0.025 | 3 ± 0 | -2.38 ± 0.02 | -8.7 ± 3.6 | 33.6 ± 17.2 | 53.1 ± 9.9 | 12.7 ± 1.0 | 16.8 ± 3.7 | 1.42 ± 1.42 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S013.png)
