# Jitter reducer - S051 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S051.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.089 ± 0.057 | 222 ± 22 | -2.45 ± 0.03 | -17.6 ± 0.1 | 22.9 ± 12.3 | 59.3 ± 18.9 | 2.9 | 39.5 ± 8.8 | 1.68 ± 0.92 |
| decision filter only | 1.082 ± 0.047 | 143 ± 11 | -2.51 ± 0.02 | -17.8 ± 0.1 | 17.5 ± 11.2 | 53.8 ± 18.1 | 3.9 ± 1.0 | 17.1 ± 3.4 | 2.21 ± 0.56 |
| command reducer only | 1.003 ± 0.035 | 2 ± 0 | -2.26 ± 0.07 | -11.5 ± 0.7 | 18.0 ± 10.4 | 45.0 ± 12.7 | 16.1 ± 4.4 | 21.0 ± 2.9 | 2.46 ± 0.28 |
| reduced (both stages) | 1.051 ± 0.039 | 2 ± 0 | -2.16 ± 0.08 | -9.8 ± 0.3 | 14.1 ± 9.8 | 48.5 ± 16.9 | 9.7 ± 2.9 | 12.9 ± 2.7 | 2.51 ± 0.61 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S051.png)
