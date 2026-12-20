# Jitter reducer - S037 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S037.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.155 ± 0.012 | 210 ± 14 | -2.44 ± 0.00 | -17.9 ± 0.0 | 26.9 ± 16.4 | 68.8 ± 16.4 | 5.8 ± 1.0 | 39.3 ± 3.7 | 0.98 ± 0.08 |
| decision filter only | 1.172 ± 0.024 | 96 ± 11 | -2.52 ± 0.00 | -17.4 ± 0.1 | 21.9 ± 9.9 | 58.1 ± 8.6 | 0.5 ± 0.5 | 8.8 ± 0.5 | 0.68 ± 0.68 |
| command reducer only | 1.096 ± 0.005 | 0 ± 0 | -2.25 ± 0.09 | -7.1 ± 0.9 | 20.6 ± 11.1 | 59.9 ± 9.2 | 9.3 ± 1.5 | 14.1 ± 0.5 | 0.78 ± 0.78 |
| reduced (both stages) | 1.141 ± 0.032 | 0 ± 0 | -2.48 ± 0.15 | -3.6 ± 2.9 | 20.2 ± 3.8 | 54.6 ± 8.0 | 4.4 ± 1.5 | 8.8 ± 0.5 | 0.06 ± 0.06 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S037.png)
