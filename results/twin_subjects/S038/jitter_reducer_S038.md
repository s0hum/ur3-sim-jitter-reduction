# Jitter reducer - S038 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S038.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.138 ± 0.051 | 192 ± 10 | -2.48 ± 0.06 | -17.3 ± 0.0 | 28.7 ± 27.5 | 65.8 ± 28.6 | 2.9 ± 1.0 | 24.9 ± 2.0 | 1.08 ± 0.38 |
| decision filter only | 1.142 ± 0.049 | 177 ± 11 | -2.49 ± 0.06 | -17.3 ± 0.0 | 28.0 ± 27.2 | 65.8 ± 28.1 | 2.9 ± 1.0 | 21.5 ± 2.4 | 1.20 ± 0.50 |
| command reducer only | 1.097 ± 0.052 | 4 ± 0 | -2.54 ± 0.04 | -12.3 ± 1.0 | 25.3 ± 24.1 | 59.9 ± 27.2 | 18.5 ± 1.0 | 16.1 ± 1.0 | 1.01 ± 0.85 |
| reduced (both stages) | 1.109 ± 0.050 | 3 ± 0 | -2.54 ± 0.03 | -11.3 ± 1.1 | 25.1 ± 24.3 | 61.6 ± 27.2 | 17.6 ± 2.0 | 15.6 ± 0.5 | 1.13 ± 0.97 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S038.png)
