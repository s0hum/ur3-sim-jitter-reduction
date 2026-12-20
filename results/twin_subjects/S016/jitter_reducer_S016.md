# Jitter reducer - S016 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S016.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.967 ± 0.052 | 206 ± 5 | -2.46 ± 0.01 | -17.7 ± 0.1 | 26.8 ± 9.2 | 48.2 ± 5.2 | 5.9 ± 2.0 | 40.2 ± 1.7 | 1.90 ± 0.17 |
| decision filter only | 0.946 ± 0.048 | 141 | -2.59 ± 0.16 | -17.7 ± 0.1 | 21.6 ± 9.8 | 41.5 ± 4.0 | 5.4 ± 0.5 | 20.2 ± 1.2 | 2.50 ± 0.16 |
| command reducer only | 0.889 ± 0.046 | 2 ± 0 | -2.18 ± 0.02 | -10.9 ± 0.3 | 23.3 ± 8.3 | 38.7 ± 3.7 | 12.7 | 23.4 ± 1.0 | 2.38 ± 0.04 |
| reduced (both stages) | 0.916 ± 0.034 | 2 ± 0 | -2.24 ± 0.03 | -10.3 ± 0.0 | 19.3 ± 7.4 | 36.8 ± 2.1 | 8.8 | 20.2 ± 1.2 | 2.69 ± 0.09 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S016.png)
