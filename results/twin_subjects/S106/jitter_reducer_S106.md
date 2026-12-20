# Jitter reducer - S106 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S106.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.135 ± 0.025 | 215 ± 17 | -2.53 ± 0.06 | -17.8 ± 0.1 | 23.7 ± 14.6 | 64.7 ± 13.5 | 8.0 ± 0.5 | 42.2 ± 7.2 | 0.18 ± 0.18 |
| decision filter only | 1.132 ± 0.026 | 214 ± 17 | -2.53 ± 0.04 | -17.9 ± 0.1 | 23.7 ± 14.6 | 64.3 ± 13.5 | 9.0 ± 1.4 | 40.6 ± 7.0 | 0.18 ± 0.18 |
| command reducer only | 1.054 ± 0.030 | 2 ± 0 | -2.45 ± 0.04 | -11.4 ± 0.7 | 20.0 ± 11.5 | 56.5 ± 12.0 | 16.1 | 22.6 ± 1.4 | 0.93 ± 0.22 |
| reduced (both stages) | 1.053 ± 0.032 | 2 ± 0 | -2.44 ± 0.05 | -11.3 ± 0.7 | 20.0 ± 11.5 | 56.4 ± 12.2 | 16.1 | 22.1 ± 1.0 | 0.93 ± 0.22 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S106.png)
