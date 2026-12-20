# Jitter reducer - S001 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S001.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.915 ± 0.000 | 150 ± 1 | -2.94 ± 0.29 | -18.0 ± 0.3 | 30.5 ± 0.5 | 31.3 ± 0.9 | 15.1 ± 3.8 | 19.7 ± 2.9 | 2.24 ± 0.41 |
| decision filter only | 0.909 ± 0.004 | 124 ± 1 | -2.88 ± 0.33 | -17.9 ± 0.2 | 28.4 ± 0.4 | 30.3 ± 0.1 | 13.2 ± 2.8 | 14.4 ± 2.4 | 2.41 ± 0.35 |
| command reducer only | 0.888 ± 0.004 | 2 ± 0 | -2.63 ± 0.35 | -9.9 ± 0.0 | 27.0 ± 1.1 | 31.1 ± 3.3 | 13.2 ± 1.9 | 14.4 ± 2.9 | 2.29 ± 0.53 |
| reduced (both stages) | 0.896 ± 0.002 | 1 ± 0 | -3.15 ± 0.82 | -9.5 ± 0.1 | 25.4 ± 2.7 | 30.7 ± 3.1 | 11.3 ± 2.8 | 12.7 ± 2.6 | 2.46 ± 0.47 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S001.png)
