# Jitter reducer - S053 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S053.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.199 ± 0.017 | 207 ± 1 | -2.54 ± 0.00 | -17.6 ± 0.1 | 16.4 ± 1.0 | 80.1 ± 0.8 | 2.0 | 40.7 ± 3.7 | 1.51 ± 0.45 |
| decision filter only | 1.175 ± 0.007 | 135 ± 1 | -2.58 ± 0.14 | -17.5 ± 0.2 | 12.6 ± 0.8 | 75.2 ± 2.3 | 4.4 ± 1.5 | 17.3 ± 1.2 | 0.43 ± 0.43 |
| command reducer only | 1.121 ± 0.016 | 1 ± 0 | -2.46 ± 0.05 | -9.7 ± 0.8 | 13.4 ± 2.2 | 72.5 ± 3.2 | 13.7 ± 1.0 | 23.4 ± 2.0 | 0.94 ± 0.41 |
| reduced (both stages) | 1.134 ± 0.011 | 1 ± 0 | -2.39 ± 0.09 | -7.5 ± 0.7 | 12.5 ± 2.1 | 69.3 ± 2.6 | 9.3 ± 2.4 | 17.3 ± 1.2 | 0.66 ± 0.66 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S053.png)
