# Jitter reducer - S105 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S105.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.728 ± 0.005 | 132 ± 20 | -2.46 ± 0.04 | -17.4 ± 0.1 | 50.2 ± 2.9 | 13.3 ± 4.2 | 2.0 ± 2.0 | 17.3 ± 3.2 | 2.08 ± 0.08 |
| decision filter only | 0.717 ± 0.006 | 123 ± 10 | -2.48 ± 0.05 | -17.7 ± 0.2 | 49.2 ± 3.6 | 12.4 ± 5.1 | 3.9 ± 3.9 | 15.4 ± 1.2 | 2.08 ± 0.08 |
| command reducer only | 0.727 ± 0.010 | 1 ± 0 | -2.12 ± 0.02 | -9.3 ± 0.6 | 43.2 ± 3.0 | 10.7 ± 5.8 | 2.9 ± 2.9 | 12.4 ± 1.2 | 2.43 ± 0.05 |
| reduced (both stages) | 0.721 ± 0.015 | 1 ± 0 | -2.11 ± 0.01 | -9.2 ± 0.5 | 42.5 ± 2.9 | 10.4 ± 6.1 | 3.4 ± 2.4 | 11.7 ± 1.5 | 2.21 ± 0.17 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S105.png)
