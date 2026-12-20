# Jitter reducer - S049 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S049.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.780 ± 0.039 | 132 ± 15 | -2.54 ± 0.08 | -17.6 ± 0.0 | 38.2 ± 8.6 | 17.0 ± 11.8 | 3.4 ± 0.5 | 16.1 ± 5.4 | 2.08 ± 0.12 |
| decision filter only | 0.777 ± 0.034 | 117 ± 3 | -2.59 ± 0.06 | -17.6 ± 0.1 | 37.0 ± 7.8 | 15.1 ± 10.8 | 4.4 ± 0.5 | 13.2 ± 2.9 | 2.15 ± 0.15 |
| command reducer only | 0.764 ± 0.023 | 1 ± 0 | -2.04 ± 0.03 | -9.3 ± 0.5 | 33.6 ± 7.4 | 13.0 ± 8.8 | 5.9 ± 2.9 | 11.7 ± 2.4 | 2.38 ± 0.10 |
| reduced (both stages) | 0.771 ± 0.027 | 1 ± 0 | -2.05 ± 0.02 | -9.1 ± 0.3 | 32.4 ± 6.6 | 11.8 ± 8.8 | 5.4 ± 3.4 | 11.5 ± 2.7 | 2.47 ± 0.15 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S049.png)
