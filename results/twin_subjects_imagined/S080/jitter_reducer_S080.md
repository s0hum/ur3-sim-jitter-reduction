# Jitter reducer - S080 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S080.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.077 ± 0.117 | 202 ± 2 | -2.42 ± 0.00 | -17.1 | 38.4 ± 36.8 | 59.5 ± 34.7 | 1.5 ± 0.5 | 30.2 ± 1.0 | 0.75 ± 0.75 |
| decision filter only | 1.105 ± 0.074 | 103 ± 2 | -2.39 ± 0.03 | -17.2 ± 0.1 | 33.3 ± 33.3 | 55.6 ± 26.2 | 0.0 | 7.6 ± 0.2 | 0.68 |
| command reducer only | 1.012 ± 0.118 | 2 ± 0 | -2.48 ± 0.04 | -8.5 ± 1.3 | 34.5 ± 33.0 | 50.7 ± 30.4 | 17.6 ± 2.9 | 17.6 | 0.71 ± 0.71 |
| reduced (both stages) | 1.107 ± 0.056 | 1 ± 0 | -2.33 ± 0.05 | -1.8 ± 1.4 | 30.1 ± 30.1 | 54.7 ± 23.5 | 5.4 ± 0.5 | 7.6 ± 0.2 | 1.16 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S080.png)
