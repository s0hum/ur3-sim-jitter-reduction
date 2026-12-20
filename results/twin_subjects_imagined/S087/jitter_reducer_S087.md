# Jitter reducer - S087 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S087.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.168 ± 0.074 | 204 ± 4 | -2.43 | nan | 32.3 ± 20.2 | 67.7 ± 20.2 | 1.0 | 36.8 ± 0.2 | 0.59 ± 0.49 |
| decision filter only | 1.167 ± 0.085 | 101 ± 10 | -2.48 ± 0.05 | -17.5 ± 0.2 | 28.5 ± 25.4 | 67.4 ± 26.5 | 1.0 ± 1.0 | 9.5 ± 1.7 | 1.69 ± 1.46 |
| command reducer only | 1.084 ± 0.069 | 1 ± 0 | -2.38 ± 0.05 | -8.1 ± 0.2 | 25.4 ± 19.2 | 61.6 ± 18.0 | 7.3 ± 0.5 | 18.3 ± 0.2 | 0.76 ± 0.29 |
| reduced (both stages) | 1.152 ± 0.061 | 0 ± 0 | -2.23 ± 0.04 | -5.7 ± 1.1 | 22.1 ± 21.5 | 68.2 ± 22.8 | 4.9 ± 2.0 | 9.5 ± 1.7 | 1.13 ± 0.75 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S087.png)
