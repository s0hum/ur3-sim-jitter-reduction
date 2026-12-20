# Jitter reducer - S105 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S105.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.183 ± 0.022 | 180 ± 14 | -2.43 ± 0.00 | -18.2 | 27.5 ± 12.4 | 70.7 ± 14.1 | 1.0 | 33.2 ± 7.8 | 1.67 ± 0.46 |
| decision filter only | 1.196 ± 0.032 | 105 ± 10 | -2.43 ± 0.00 | -17.3 | 21.4 ± 13.9 | 71.1 ± 17.9 | 0.0 | 10.0 ± 2.2 | 0.73 ± 0.73 |
| command reducer only | 1.133 ± 0.020 | 2 ± 0 | -2.38 ± 0.01 | -6.8 ± 3.9 | 24.7 ± 12.6 | 67.9 ± 15.3 | 9.3 ± 0.5 | 20.7 ± 2.7 | 1.97 ± 0.45 |
| reduced (both stages) | 1.184 ± 0.027 | 1 ± 0 | -2.36 ± 0.02 | 0.3 ± 4.7 | 20.4 ± 13.4 | 70.6 ± 17.5 | 7.8 ± 1.0 | 10.0 ± 2.2 | 0.89 ± 0.89 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S105.png)
