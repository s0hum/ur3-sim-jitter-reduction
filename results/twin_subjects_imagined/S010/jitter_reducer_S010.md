# Jitter reducer - S010 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S010.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.094 ± 0.087 | 195 ± 3 | -2.43 ± 0.00 | -18.4 | 40.2 ± 25.2 | 59.6 ± 25.4 | 2.4 ± 1.5 | 39.0 ± 4.4 | 0.20 ± 0.20 |
| decision filter only | 1.110 ± 0.081 | 117 ± 8 | -2.43 ± 0.00 | -17.3 | 35.4 ± 28.2 | 60.4 ± 26.8 | 0.0 | 11.2 ± 1.5 | 0.55 ± 0.25 |
| command reducer only | 0.988 ± 0.057 | 1 ± 0 | -2.26 ± 0.00 | -8.4 ± 0.1 | 33.4 ± 19.6 | 54.3 ± 23.9 | 10.7 ± 1.0 | 18.5 ± 2.9 | 0.47 ± 0.29 |
| reduced (both stages) | 1.078 ± 0.054 | 0 ± 0 | -2.29 ± 0.04 | -4.1 ± 2.6 | 31.3 ± 22.6 | 56.0 ± 20.2 | 6.8 ± 2.0 | 10.7 ± 1.5 | 0.93 ± 0.63 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S010.png)
