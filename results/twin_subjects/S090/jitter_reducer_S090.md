# Jitter reducer - S090 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S090.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.0, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.082 ± 0.039 | 195 ± 12 | -2.50 ± 0.07 | -17.5 ± 0.2 | 25.8 ± 25.4 | 54.6 ± 9.3 | 7.3 ± 3.4 | 27.6 ± 3.7 | 1.85 ± 1.85 |
| decision filter only | 1.031 ± 0.008 | 119 ± 8 | -2.43 ± 0.02 | -17.3 ± 0.0 | 29.6 ± 29.6 | 43.0 ± 10.0 | 2.0 ± 1.0 | 10.2 ± 2.4 | 0.03 |
| command reducer only | 1.010 ± 0.027 | 2 ± 0 | -2.41 ± 0.11 | -11.0 ± 0.8 | 22.7 ± 22.7 | 44.6 ± 8.6 | 17.1 ± 2.4 | 16.8 ± 4.6 | 0.00 |
| reduced (both stages) | 0.998 ± 0.002 | 1 ± 0 | -2.22 ± 0.15 | -7.8 ± 1.7 | 29.0 ± 29.0 | 38.4 ± 9.7 | 9.8 ± 1.0 | 10.2 ± 2.4 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S090.png)
