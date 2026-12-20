# Jitter reducer - S035 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S035.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.888 ± 0.113 | 151 ± 19 | -2.59 ± 0.06 | -17.9 ± 0.1 | 41.2 ± 11.6 | 33.8 ± 9.6 | 11.3 | 22.8 ± 4.1 | 1.22 ± 0.46 |
| decision filter only | 0.856 ± 0.098 | 137 ± 11 | -3.05 ± 0.26 | -18.3 ± 0.0 | 38.0 ± 10.9 | 29.4 ± 8.9 | 15.1 ± 1.9 | 18.2 ± 2.4 | 1.31 ± 0.38 |
| command reducer only | 0.845 ± 0.100 | 2 ± 0 | -2.25 ± 0.01 | -9.4 ± 0.9 | 39.2 ± 11.0 | 30.4 ± 9.8 | 10.9 ± 1.4 | 17.0 ± 3.1 | 1.28 ± 0.27 |
| reduced (both stages) | 0.820 ± 0.091 | 1 ± 0 | -2.29 ± 0.01 | -9.3 ± 0.7 | 36.1 ± 11.5 | 27.4 ± 9.9 | 11.3 ± 1.9 | 15.6 ± 3.1 | 1.44 ± 0.11 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S035.png)
