# Jitter reducer - S038 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S038.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.148 ± 0.033 | 174 ± 12 | -2.63 ± 0.02 | -18.0 ± 0.1 | 8.8 ± 8.8 | 77.1 ± 13.8 | 7.3 ± 1.5 | 22.9 ± 1.5 | 1.56 |
| decision filter only | 1.125 ± 0.057 | 90 ± 28 | -2.59 ± 0.12 | -17.6 ± 0.1 | 3.1 ± 3.1 | 70.4 ± 20.0 | 2.0 ± 1.0 | 6.1 ± 2.7 | 2.20 |
| command reducer only | 1.114 ± 0.027 | 3 ± 0 | -2.49 ± 0.12 | -10.9 ± 2.2 | 8.0 ± 8.0 | 72.2 ± 10.0 | 16.1 ± 4.4 | 19.8 ± 1.7 | 1.82 |
| reduced (both stages) | 1.117 ± 0.049 | 2 ± 0 | -2.41 ± 0.05 | -1.9 ± 6.5 | 3.1 ± 3.1 | 69.2 ± 18.6 | 6.8 ± 3.9 | 6.1 ± 2.7 | 1.21 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S038.png)
