# Jitter reducer - S065 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S065.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.989 ± 0.011 | 179 ± 7 | -2.55 ± 0.02 | -17.8 ± 0.0 | 16.2 ± 14.6 | 41.5 ± 8.1 | 8.5 ± 0.9 | 22.3 ± 3.1 | 1.77 ± 0.06 |
| decision filter only | 0.994 ± 0.015 | 153 ± 11 | -2.57 ± 0.02 | -17.7 ± 0.1 | 14.3 ± 13.5 | 41.0 ± 7.9 | 5.7 ± 1.9 | 16.1 ± 4.6 | 2.73 ± 0.67 |
| command reducer only | 0.944 ± 0.013 | 3 ± 0 | -2.25 ± 0.03 | -12.5 ± 0.1 | 12.5 ± 11.3 | 32.8 ± 6.1 | 14.6 ± 5.2 | 15.4 ± 5.3 | 2.10 ± 0.14 |
| reduced (both stages) | 0.966 ± 0.022 | 3 ± 0 | -2.19 ± 0.01 | -12.1 ± 0.1 | 10.7 ± 10.2 | 33.7 ± 6.0 | 11.3 ± 5.7 | 11.8 ± 5.0 | 3.00 ± 0.80 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S065.png)
