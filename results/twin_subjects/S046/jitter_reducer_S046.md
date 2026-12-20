# Jitter reducer - S046 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S046.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.966 ± 0.083 | 146 ± 2 | -2.45 ± 0.03 | -17.6 ± 0.2 | 36.1 ± 0.6 | 44.4 ± 6.9 | 7.6 ± 2.8 | 17.5 ± 0.7 | 1.63 ± 0.35 |
| decision filter only | 0.950 ± 0.082 | 143 ± 2 | -2.54 ± 0.07 | -18.1 ± 0.1 | 34.7 ± 1.6 | 42.2 ± 6.4 | 12.3 ± 2.8 | 16.1 ± 0.7 | 1.77 ± 0.31 |
| command reducer only | 0.949 ± 0.086 | 2 ± 0 | -2.19 ± 0.08 | -9.6 ± 0.2 | 32.0 ± 0.3 | 43.3 ± 9.2 | 5.7 ± 1.9 | 15.1 ± 2.2 | 1.99 ± 0.31 |
| reduced (both stages) | 0.933 ± 0.087 | 2 ± 0 | -2.19 ± 0.09 | -9.6 ± 0.1 | 31.1 ± 0.2 | 41.6 ± 8.4 | 7.6 ± 0.9 | 14.9 ± 1.9 | 2.06 ± 0.26 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S046.png)
