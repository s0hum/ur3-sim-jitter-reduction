# Jitter reducer - S008 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S008.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.107 ± 0.056 | 153 ± 11 | -2.63 ± 0.06 | -18.3 ± 0.1 | 31.3 ± 22.6 | 58.5 ± 19.9 | 11.2 ± 0.5 | 22.4 ± 3.4 | 1.08 ± 0.02 |
| decision filter only | 1.090 ± 0.037 | 102 ± 10 | -2.71 ± 0.08 | -17.9 ± 0.1 | 27.3 ± 19.5 | 53.5 ± 19.2 | 8.3 ± 0.5 | 10.0 ± 2.2 | 0.63 ± 0.63 |
| command reducer only | 1.085 ± 0.041 | 1 ± 0 | -2.41 ± 0.06 | -5.5 ± 3.1 | 27.0 ± 19.5 | 59.1 ± 17.7 | 11.7 ± 2.0 | 14.6 ± 2.0 | 0.65 ± 0.65 |
| reduced (both stages) | 1.093 ± 0.015 | 1 ± 0 | -2.40 ± 0.08 | -5.1 ± 3.6 | 24.4 ± 15.6 | 54.5 ± 15.1 | 9.3 ± 1.5 | 9.0 ± 2.7 | 0.77 ± 0.77 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S008.png)
