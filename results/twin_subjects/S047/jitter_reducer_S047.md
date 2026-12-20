# Jitter reducer - S047 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S047.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 3}`
- command reducer: gate 0.1 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.019 ± 0.100 | 196 ± 16 | -2.48 ± 0.00 | -17.8 ± 0.1 | 35.5 ± 33.1 | 58.0 ± 31.2 | 7.8 ± 3.9 | 28.5 ± 2.7 | 0.69 ± 0.69 |
| decision filter only | 0.981 ± 0.124 | 129 ± 11 | -2.44 ± 0.02 | -17.3 ± 0.1 | 37.5 ± 35.1 | 49.8 ± 33.5 | 3.4 ± 0.5 | 10.5 ± 1.7 | 0.78 ± 0.78 |
| command reducer only | 0.937 ± 0.101 | 2 ± 0 | -2.38 ± 0.05 | -10.1 ± 2.2 | 33.4 ± 31.6 | 46.1 ± 28.0 | 18.0 ± 2.4 | 16.3 ± 1.7 | 0.73 ± 0.73 |
| reduced (both stages) | 0.951 ± 0.121 | 1 ± 0 | -2.29 ± 0.01 | -8.3 ± 2.7 | 35.5 ± 33.0 | 42.7 ± 29.6 | 9.3 ± 0.5 | 10.2 ± 1.5 | 1.13 ± 0.83 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S047.png)
