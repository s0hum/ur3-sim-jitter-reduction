# Jitter reducer - S101 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S101.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.0, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.102 ± 0.020 | 218 ± 5 | -2.62 ± 0.02 | -17.8 ± 0.2 | 16.2 ± 14.1 | 64.4 ± 10.9 | 7.1 ± 0.5 | 41.0 ± 4.1 | 1.17 ± 0.51 |
| decision filter only | 1.094 ± 0.016 | 153 ± 7 | -2.60 ± 0.03 | -17.7 ± 0.1 | 15.3 ± 12.9 | 58.6 ± 7.8 | 2.8 ± 0.9 | 21.4 ± 1.2 | 1.34 ± 0.51 |
| command reducer only | 1.020 ± 0.010 | 2 ± 0 | -2.41 ± 0.01 | -11.7 ± 0.8 | 13.3 ± 11.9 | 53.3 ± 4.7 | 18.9 | 24.7 ± 1.7 | 0.88 ± 0.88 |
| reduced (both stages) | 1.053 ± 0.005 | 2 ± 0 | -2.45 ± 0.07 | -10.6 ± 1.0 | 13.9 ± 10.9 | 53.7 ± 3.6 | 12.3 ± 3.8 | 21.4 ± 1.2 | 1.23 ± 0.24 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S101.png)
