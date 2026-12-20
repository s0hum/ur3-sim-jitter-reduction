# Jitter reducer - S022 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S022.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.061 ± 0.032 | 184 ± 1 | -3.04 ± 0.22 | -17.8 ± 0.2 | 21.5 ± 9.3 | 56.2 ± 8.5 | 8.0 ± 2.4 | 24.2 ± 1.7 | 1.10 ± 0.27 |
| decision filter only | 1.058 ± 0.031 | 183 ± 3 | -3.04 ± 0.21 | -17.9 ± 0.1 | 21.3 ± 9.1 | 55.7 ± 8.6 | 8.5 ± 2.8 | 24.0 ± 1.4 | 1.10 ± 0.27 |
| command reducer only | 1.003 ± 0.037 | 2 ± 0 | -2.67 ± 0.01 | -10.1 ± 1.0 | 18.2 ± 6.0 | 49.1 ± 6.7 | 13.2 ± 1.9 | 12.5 ± 1.9 | 1.50 ± 0.35 |
| reduced (both stages) | 1.000 ± 0.038 | 2 ± 0 | -2.67 ± 0.01 | -10.1 ± 1.0 | 18.1 ± 5.9 | 48.7 ± 6.7 | 13.7 ± 2.4 | 12.2 ± 2.2 | 1.50 ± 0.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S022.png)
