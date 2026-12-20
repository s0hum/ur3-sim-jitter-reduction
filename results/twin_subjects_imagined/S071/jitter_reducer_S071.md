# Jitter reducer - S071 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S071.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.090 ± 0.015 | 171 ± 1 | -2.54 ± 0.04 | -17.8 ± 0.1 | 32.1 ± 11.0 | 55.5 ± 11.3 | 7.6 ± 0.9 | 29.5 ± 0.2 | 1.03 ± 0.67 |
| decision filter only | 1.077 ± 0.013 | 135 ± 5 | -2.49 ± 0.00 | -17.8 ± 0.3 | 30.4 ± 12.0 | 55.3 ± 12.1 | 10.9 ± 0.5 | 19.0 ± 1.7 | 0.85 ± 0.85 |
| command reducer only | 1.025 ± 0.013 | 1 ± 0 | -2.29 ± 0.06 | -9.2 ± 0.2 | 30.0 ± 10.9 | 51.7 ± 10.2 | 10.9 ± 1.4 | 19.4 ± 1.2 | 1.21 ± 0.95 |
| reduced (both stages) | 1.035 ± 0.013 | 1 ± 0 | -2.19 ± 0.00 | -9.2 ± 0.4 | 29.2 ± 12.6 | 54.1 ± 11.5 | 9.9 ± 0.5 | 14.4 ± 1.9 | 1.06 ± 1.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S071.png)
