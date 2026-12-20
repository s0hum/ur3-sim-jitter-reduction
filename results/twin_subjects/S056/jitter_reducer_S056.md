# Jitter reducer - S056 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S056.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.072 ± 0.075 | 183 ± 18 | -2.45 ± 0.01 | -17.5 ± 0.1 | 23.7 ± 9.9 | 66.7 ± 9.2 | 6.8 ± 1.0 | 32.9 ± 6.1 | 1.04 ± 0.36 |
| decision filter only | 1.038 ± 0.064 | 156 ± 12 | -2.77 ± 0.01 | -18.3 ± 0.1 | 21.0 ± 8.4 | 57.8 ± 8.0 | 13.7 ± 1.0 | 24.4 ± 2.4 | 0.96 ± 0.50 |
| command reducer only | 1.034 ± 0.061 | 3 ± 0 | -2.48 ± 0.02 | -12.7 ± 0.7 | 22.3 ± 8.5 | 61.0 ± 5.8 | 13.2 ± 2.4 | 32.0 ± 5.6 | 1.17 ± 0.47 |
| reduced (both stages) | 1.010 ± 0.056 | 3 ± 0 | -2.48 ± 0.03 | -12.2 ± 0.6 | 20.6 ± 7.3 | 54.5 ± 5.4 | 15.1 ± 0.5 | 24.4 ± 2.4 | 1.01 ± 0.66 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S056.png)
