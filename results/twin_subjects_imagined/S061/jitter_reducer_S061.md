# Jitter reducer - S061 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S061.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.062 ± 0.016 | 215 ± 13 | -2.54 ± 0.05 | -17.8 ± 0.2 | 39.6 ± 12.7 | 52.6 ± 10.7 | 7.6 ± 1.9 | 39.4 ± 5.8 | 0.92 ± 0.92 |
| decision filter only | 1.025 ± 0.003 | 160 ± 12 | -2.80 ± 0.06 | -18.2 ± 0.0 | 35.7 ± 11.8 | 46.2 ± 10.8 | 11.8 ± 4.3 | 24.2 ± 4.1 | 1.09 ± 1.09 |
| command reducer only | 1.008 ± 0.007 | 4 ± 0 | -2.59 ± 0.04 | -12.9 ± 0.4 | 37.1 ± 11.6 | 48.2 ± 10.8 | 23.6 ± 5.7 | 32.4 ± 5.5 | 1.07 ± 0.99 |
| reduced (both stages) | 1.001 ± 0.005 | 3 ± 0 | -2.58 ± 0.08 | -11.9 ± 0.3 | 33.6 ± 11.6 | 45.1 ± 11.3 | 18.9 ± 4.7 | 22.3 ± 3.6 | 1.25 ± 1.16 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S061.png)
