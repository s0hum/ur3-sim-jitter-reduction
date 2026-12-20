# Jitter reducer - S085 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S085.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.965 ± 0.130 | 156 ± 8 | -2.74 ± 0.05 | -17.8 ± 0.1 | 30.6 ± 24.7 | 38.9 ± 24.9 | 8.3 ± 2.4 | 22.2 ± 2.7 | 1.51 ± 0.93 |
| decision filter only | 0.928 ± 0.143 | 125 ± 6 | -3.20 ± 0.29 | -18.1 ± 0.2 | 27.1 ± 24.4 | 33.0 ± 25.0 | 15.1 ± 7.3 | 12.4 ± 2.2 | 2.03 ± 1.33 |
| command reducer only | 0.925 ± 0.135 | 2 ± 0 | -2.44 ± 0.03 | -9.8 ± 0.2 | 28.3 ± 24.7 | 34.4 ± 23.4 | 9.8 ± 2.0 | 13.9 ± 2.7 | 1.83 ± 1.09 |
| reduced (both stages) | 0.905 ± 0.146 | 1 ± 0 | -2.54 ± 0.04 | -9.5 ± 0.2 | 25.3 ± 24.1 | 31.3 ± 23.5 | 11.2 ± 4.4 | 10.0 ± 1.2 | 2.34 ± 1.39 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S085.png)
