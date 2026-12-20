# Jitter reducer - S102 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S102.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.067 ± 0.044 | 185 ± 10 | -2.59 ± 0.12 | -17.7 ± 0.2 | 4.5 ± 2.2 | 67.1 ± 13.7 | 5.4 ± 2.4 | 23.7 ± 1.2 | 1.48 ± 1.48 |
| decision filter only | 1.015 ± 0.046 | 134 ± 16 | -2.92 ± 0.16 | -18.1 ± 0.1 | 2.8 ± 0.7 | 55.0 ± 15.3 | 10.7 ± 3.9 | 14.4 ± 1.7 | 1.73 ± 1.57 |
| command reducer only | 1.025 ± 0.054 | 3 ± 0 | -2.33 ± 0.09 | -11.1 ± 1.5 | 4.0 ± 1.5 | 60.9 ± 17.3 | 20.5 ± 1.0 | 18.8 ± 1.7 | 1.66 ± 1.54 |
| reduced (both stages) | 0.993 ± 0.056 | 2 ± 0 | -2.37 ± 0.26 | -10.6 ± 1.0 | 2.2 ± 0.2 | 52.7 ± 17.6 | 17.0 ± 0.5 | 12.7 ± 1.0 | 1.95 ± 1.57 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S102.png)
