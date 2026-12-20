# Jitter reducer - S021 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S021.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.064 ± 0.094 | 185 ± 11 | -2.82 ± 0.40 | -17.5 ± 0.3 | 20.9 ± 14.0 | 68.1 ± 20.4 | 8.5 ± 0.9 | 30.2 ± 8.2 | 1.56 ± 0.61 |
| decision filter only | 1.033 ± 0.110 | 171 ± 2 | -2.68 ± 0.23 | -18.1 ± 0.5 | 16.8 ± 9.9 | 62.3 ± 23.4 | 12.8 ± 6.1 | 23.5 ± 3.4 | 1.58 ± 0.58 |
| command reducer only | 1.008 ± 0.104 | 2 ± 0 | -2.34 ± 0.10 | -9.7 ± 1.1 | 18.9 ± 13.3 | 59.9 ± 20.7 | 12.8 ± 2.4 | 20.9 ± 5.0 | 1.88 ± 0.60 |
| reduced (both stages) | 0.985 ± 0.114 | 2 ± 0 | -2.42 ± 0.07 | -9.6 ± 1.1 | 14.9 ± 9.1 | 55.6 ± 22.4 | 13.7 ± 1.4 | 18.0 ± 2.6 | 1.86 ± 0.61 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S021.png)
