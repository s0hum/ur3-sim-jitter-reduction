# Jitter reducer - S028 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S028.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.879 ± 0.055 | 169 ± 15 | -2.49 ± 0.04 | -17.4 ± 0.0 | 43.6 ± 15.4 | 25.6 ± 11.4 | 3.9 | 25.9 ± 7.8 | 1.40 ± 0.10 |
| decision filter only | 0.879 ± 0.055 | 169 ± 15 | -2.49 ± 0.04 | -17.4 ± 0.0 | 43.6 ± 15.4 | 25.6 ± 11.4 | 3.9 | 25.9 ± 7.8 | 1.40 ± 0.10 |
| command reducer only | 0.839 ± 0.030 | 2 ± 0 | -2.16 ± 0.02 | -10.4 ± 0.1 | 37.1 ± 13.0 | 20.5 ± 9.0 | 7.3 ± 0.5 | 15.9 ± 3.2 | 1.66 ± 0.16 |
| reduced (both stages) | 0.839 ± 0.030 | 2 ± 0 | -2.16 ± 0.02 | -10.4 ± 0.1 | 37.1 ± 13.0 | 20.5 ± 9.0 | 7.3 ± 0.5 | 15.9 ± 3.2 | 1.66 ± 0.16 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S028.png)
