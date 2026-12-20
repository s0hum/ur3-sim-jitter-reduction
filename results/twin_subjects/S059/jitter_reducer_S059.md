# Jitter reducer - S059 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S059.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.028 ± 0.051 | 185 ± 17 | -2.54 ± 0.01 | -17.6 ± 0.1 | 16.2 ± 12.1 | 43.4 ± 14.9 | 4.9 ± 1.0 | 28.3 ± 5.9 | 2.12 ± 0.46 |
| decision filter only | 1.011 ± 0.052 | 154 ± 16 | -2.52 ± 0.05 | -17.6 ± 0.2 | 15.3 ± 11.2 | 39.1 ± 15.1 | 4.9 | 20.5 ± 5.9 | 2.23 ± 0.35 |
| command reducer only | 0.970 ± 0.034 | 2 ± 0 | -2.14 ± 0.02 | -10.9 ± 0.0 | 12.3 ± 9.2 | 33.8 ± 10.0 | 11.2 ± 0.5 | 18.5 ± 1.5 | 2.44 ± 0.46 |
| reduced (both stages) | 0.969 ± 0.038 | 2 ± 0 | -2.04 ± 0.01 | -10.7 ± 0.0 | 12.2 ± 9.2 | 32.3 ± 11.4 | 8.3 ± 0.5 | 16.1 ± 2.4 | 1.75 ± 0.31 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S059.png)
