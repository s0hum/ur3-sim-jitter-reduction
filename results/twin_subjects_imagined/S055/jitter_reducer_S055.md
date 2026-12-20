# Jitter reducer - S055 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S055.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.026 ± 0.037 | 182 ± 11 | -2.49 ± 0.01 | -17.9 ± 0.1 | 46.3 ± 10.2 | 48.1 ± 6.8 | 10.2 ± 3.4 | 28.8 ± 2.4 | 0.88 ± 0.88 |
| decision filter only | 0.980 ± 0.011 | 98 ± 3 | -2.62 ± 0.09 | -18.0 ± 0.1 | 43.2 ± 14.9 | 42.9 ± 10.8 | 9.8 ± 2.0 | 10.0 ± 0.7 | 1.19 ± 1.19 |
| command reducer only | 0.971 ± 0.026 | 2 ± 0 | -2.38 ± 0.07 | -9.3 ± 1.0 | 41.9 ± 10.9 | 46.0 ± 8.4 | 14.1 ± 1.5 | 17.1 ± 0.5 | 1.19 ± 1.19 |
| reduced (both stages) | 0.974 ± 0.006 | 1 ± 0 | -2.31 ± 0.02 | 0.4 ± 9.7 | 40.1 ± 16.1 | 43.0 ± 12.0 | 6.3 ± 2.4 | 10.0 ± 0.7 | 1.37 ± 1.33 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S055.png)
