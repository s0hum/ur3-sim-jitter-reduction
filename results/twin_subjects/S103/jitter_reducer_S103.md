# Jitter reducer - S103 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S103.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.912 ± 0.038 | 171 ± 10 | -2.55 ± 0.04 | -17.6 ± 0.0 | 54.4 ± 7.9 | 31.3 ± 3.8 | 3.8 ± 0.9 | 27.4 ± 1.0 | 0.08 ± 0.08 |
| decision filter only | 0.855 ± 0.039 | 148 ± 7 | -2.76 ± 0.19 | -18.2 ± 0.1 | 49.9 ± 8.9 | 25.7 ± 2.0 | 16.1 ± 1.9 | 20.9 ± 0.7 | 0.83 ± 0.43 |
| command reducer only | 0.867 ± 0.029 | 2 ± 0 | -2.32 ± 0.06 | -9.9 ± 0.2 | 51.5 ± 9.1 | 28.6 ± 2.3 | 12.8 ± 1.4 | 18.7 ± 1.4 | 0.48 ± 0.19 |
| reduced (both stages) | 0.822 ± 0.034 | 2 ± 0 | -2.29 ± 0.14 | -9.7 ± 0.1 | 46.8 ± 9.2 | 22.8 ± 1.1 | 14.2 ± 1.9 | 15.6 ± 1.7 | 1.11 ± 0.40 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S103.png)
