# Jitter reducer - S070 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S070.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.973 ± 0.043 | 163 ± 3 | -2.74 ± 0.07 | -18.2 ± 0.1 | 42.3 ± 3.6 | 41.0 ± 7.3 | 8.8 ± 1.0 | 30.7 ± 0.5 | 1.49 ± 0.79 |
| decision filter only | 0.963 ± 0.048 | 122 ± 2 | -2.84 ± 0.01 | -18.2 ± 0.0 | 37.0 ± 6.2 | 39.3 ± 8.2 | 10.2 ± 2.4 | 17.8 ± 0.7 | 2.02 ± 0.46 |
| command reducer only | 0.947 ± 0.045 | 2 ± 0 | -2.43 ± 0.01 | -9.8 ± 0.1 | 39.2 ± 4.2 | 41.6 ± 8.6 | 9.3 ± 1.5 | 22.0 ± 0.5 | 1.80 ± 0.78 |
| reduced (both stages) | 0.956 ± 0.049 | 1 ± 0 | -2.44 ± 0.00 | -9.4 ± 0.4 | 33.5 ± 7.0 | 40.0 ± 8.5 | 8.8 ± 1.0 | 15.9 ± 0.2 | 1.88 ± 0.29 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S070.png)
