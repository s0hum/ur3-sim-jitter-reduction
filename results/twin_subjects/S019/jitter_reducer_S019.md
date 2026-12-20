# Jitter reducer - S019 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S019.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.815 ± 0.035 | 158 ± 13 | -2.53 ± 0.10 | -17.7 ± 0.0 | 49.8 ± 4.0 | 28.5 ± 0.9 | 7.3 ± 0.5 | 27.1 ± 5.1 | 1.46 ± 0.26 |
| decision filter only | 0.782 ± 0.029 | 117 ± 4 | -2.91 ± 0.18 | -18.0 ± 0.1 | 43.4 ± 5.0 | 20.8 ± 0.1 | 10.7 ± 2.9 | 15.6 | 1.66 ± 0.20 |
| command reducer only | 0.785 ± 0.033 | 2 ± 0 | -2.23 ± 0.03 | -9.7 ± 0.2 | 44.5 ± 4.8 | 25.0 ± 0.4 | 8.3 ± 0.5 | 20.5 ± 2.4 | 1.79 ± 0.39 |
| reduced (both stages) | 0.782 ± 0.030 | 1 ± 0 | -2.19 ± 0.11 | -9.3 ± 0.1 | 37.9 ± 6.1 | 21.3 ± 0.1 | 7.8 ± 1.0 | 14.1 | 1.97 ± 0.19 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S019.png)
