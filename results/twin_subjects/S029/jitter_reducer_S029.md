# Jitter reducer - S029 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S029.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.878 ± 0.107 | 136 ± 17 | -2.43 ± 0.01 | -17.4 ± 0.1 | 34.6 ± 19.5 | 21.7 ± 15.9 | 1.9 ± 1.9 | 15.5 ± 4.8 | 2.18 ± 0.18 |
| decision filter only | 0.878 ± 0.106 | 136 ± 17 | -2.43 ± 0.01 | -17.4 ± 0.1 | 34.4 ± 19.3 | 21.7 ± 15.9 | 1.9 ± 1.9 | 15.5 ± 4.8 | 2.18 ± 0.18 |
| command reducer only | 0.865 ± 0.078 | 1 ± 0 | -2.13 ± 0.08 | -9.5 ± 0.2 | 28.6 ± 18.3 | 17.8 ± 11.7 | 5.8 ± 1.9 | 10.6 ± 1.5 | 2.51 ± 0.20 |
| reduced (both stages) | 0.865 ± 0.077 | 1 ± 0 | -2.13 ± 0.07 | -9.5 ± 0.2 | 28.2 ± 17.9 | 17.8 ± 11.7 | 5.8 ± 1.9 | 10.4 ± 1.7 | 2.54 ± 0.17 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S029.png)
