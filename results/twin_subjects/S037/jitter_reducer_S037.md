# Jitter reducer - S037 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S037.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.958 ± 0.046 | 159 ± 1 | -2.46 ± 0.03 | -17.6 ± 0.1 | 15.9 ± 8.9 | 52.5 ± 8.0 | 2.9 | 21.5 | 2.28 ± 0.02 |
| decision filter only | 0.960 ± 0.042 | 125 ± 1 | -2.51 ± 0.07 | -17.5 ± 0.1 | 13.6 ± 8.2 | 47.8 ± 6.5 | 2.9 | 13.7 ± 1.0 | 2.14 ± 0.14 |
| command reducer only | 0.923 ± 0.045 | 3 ± 0 | -2.28 ± 0.02 | -11.2 ± 0.1 | 13.5 ± 8.1 | 46.4 ± 7.4 | 8.3 ± 0.5 | 18.3 ± 0.2 | 2.57 ± 0.28 |
| reduced (both stages) | 0.942 ± 0.040 | 2 ± 0 | -2.28 ± 0.05 | -10.7 ± 0.1 | 12.2 ± 7.5 | 43.3 ± 5.7 | 7.3 ± 0.5 | 13.7 ± 1.0 | 2.21 ± 0.31 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S037.png)
