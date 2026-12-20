# Jitter reducer - S073 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S073.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.169 ± 0.044 | 188 ± 2 | -2.43 ± 0.01 | -17.9 ± 0.1 | 28.6 ± 21.4 | 67.6 ± 24.4 | 1.0 | 33.2 ± 1.5 | 0.61 ± 0.61 |
| decision filter only | 1.149 ± 0.056 | 136 ± 7 | -2.52 ± 0.07 | -17.8 ± 0.2 | 25.7 ± 21.8 | 62.7 ± 27.2 | 2.4 ± 0.5 | 17.8 ± 2.2 | 0.86 ± 0.86 |
| command reducer only | 1.099 ± 0.048 | 1 ± 0 | -2.43 ± 0.02 | -9.6 ± 0.3 | 24.2 ± 19.0 | 60.0 ± 26.3 | 10.7 ± 1.9 | 17.6 ± 2.4 | 0.96 ± 0.96 |
| reduced (both stages) | 1.105 ± 0.050 | 1 ± 0 | -2.43 ± 0.01 | -8.6 ± 1.0 | 24.1 ± 20.6 | 59.7 ± 26.8 | 9.7 ± 2.9 | 17.6 ± 2.4 | 0.91 ± 0.91 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S073.png)
