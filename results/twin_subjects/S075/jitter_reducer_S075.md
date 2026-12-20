# Jitter reducer - S075 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S075.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.049 ± 0.096 | 163 ± 15 | -2.55 ± 0.10 | -17.9 ± 0.0 | 37.3 ± 9.9 | 50.0 ± 15.3 | 7.8 ± 1.0 | 26.3 ± 4.4 | 0.88 ± 0.88 |
| decision filter only | 1.028 ± 0.092 | 151 ± 16 | -2.86 ± 0.27 | -18.2 ± 0.3 | 35.5 ± 8.8 | 46.0 ± 15.8 | 17.1 ± 0.5 | 22.0 ± 6.8 | 0.88 ± 0.88 |
| command reducer only | 1.008 ± 0.088 | 2 ± 0 | -2.39 ± 0.01 | -7.7 ± 2.5 | 34.8 ± 11.3 | 49.2 ± 15.3 | 13.7 ± 1.0 | 20.0 ± 4.9 | 1.06 ± 1.06 |
| reduced (both stages) | 0.991 ± 0.085 | 2 ± 0 | -2.41 ± 0.03 | -7.8 ± 2.4 | 33.7 ± 10.5 | 45.7 ± 15.0 | 17.6 ± 1.0 | 18.0 ± 5.9 | 1.06 ± 1.06 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S075.png)
