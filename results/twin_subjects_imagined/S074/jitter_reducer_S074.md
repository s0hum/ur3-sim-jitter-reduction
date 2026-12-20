# Jitter reducer - S074 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S074.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.168 ± 0.028 | 187 ± 7 | -2.47 ± 0.05 | -17.5 ± 0.2 | 24.3 ± 14.3 | 67.9 ± 18.6 | 6.3 ± 1.5 | 25.4 ± 1.0 | 0.00 |
| decision filter only | 1.119 ± 0.039 | 90 ± 15 | -2.61 ± 0.03 | -17.5 ± 0.0 | 27.2 ± 15.4 | 58.1 ± 23.6 | 0.5 ± 0.5 | 5.9 ± 1.5 | 0.20 ± 0.20 |
| command reducer only | 1.082 ± 0.040 | 1 ± 0 | -2.29 ± 0.00 | -7.2 ± 1.2 | 26.0 ± 15.4 | 57.2 ± 18.3 | 11.7 ± 1.0 | 14.9 ± 0.2 | 0.03 ± 0.03 |
| reduced (both stages) | 1.091 ± 0.050 | 1 ± 0 | -2.51 ± 0.07 | 1.1 ± 1.5 | 27.0 ± 16.5 | 53.5 ± 23.3 | 4.4 ± 1.5 | 5.9 ± 1.5 | 0.41 ± 0.41 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S074.png)
