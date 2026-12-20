# Jitter reducer - S085 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S085.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.043 ± 0.094 | 152 ± 6 | -2.52 ± 0.09 | -17.7 ± 0.1 | 33.3 ± 33.3 | 50.6 ± 27.3 | 5.9 | 14.1 ± 0.5 | 1.40 |
| decision filter only | 1.028 ± 0.097 | 121 ± 7 | -2.62 ± 0.08 | -18.0 ± 0.0 | 31.4 ± 31.4 | 46.4 ± 25.1 | 6.3 ± 0.5 | 10.5 ± 1.2 | 1.66 |
| command reducer only | 1.014 ± 0.081 | 2 ± 0 | -2.42 ± 0.05 | -9.9 ± 1.6 | 29.9 ± 29.9 | 45.6 ± 23.7 | 14.1 ± 2.4 | 12.2 ± 1.5 | 1.86 |
| reduced (both stages) | 1.017 ± 0.081 | 1 ± 0 | -2.39 ± 0.07 | -9.7 ± 1.4 | 28.7 ± 28.7 | 44.7 ± 23.3 | 11.2 ± 3.4 | 9.5 ± 2.2 | 1.98 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S085.png)
