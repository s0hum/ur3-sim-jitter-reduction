# Jitter reducer - S058 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S058.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.140 ± 0.024 | 187 ± 29 | -2.54 ± 0.04 | -18.6 ± 0.6 | 26.2 ± 21.3 | 62.0 ± 12.7 | 4.4 ± 3.4 | 29.5 ± 7.6 | 0.88 ± 0.07 |
| decision filter only | 1.090 ± 0.076 | 100 ± 25 | -3.35 ± 0.92 | -17.6 | 22.0 ± 21.8 | 48.4 ± 1.2 | 2.0 ± 1.0 | 7.1 ± 4.6 | 0.28 ± 0.28 |
| command reducer only | 1.059 ± 0.029 | 0 ± 0 | -2.14 ± 0.15 | -7.4 ± 0.2 | 18.6 ± 16.0 | 52.6 ± 8.8 | 12.7 ± 2.9 | 14.4 ± 2.2 | 1.49 ± 0.45 |
| reduced (both stages) | 1.059 ± 0.089 | 0 ± 0 | -2.25 ± 0.08 | -5.8 ± 0.3 | 17.6 ± 15.5 | 44.2 ± 6.1 | 6.8 ± 2.0 | 6.6 ± 4.6 | 0.04 ± 0.04 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S058.png)
