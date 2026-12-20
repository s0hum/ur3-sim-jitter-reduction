# Jitter reducer - S032 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S032.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.6, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.778 ± 0.018 | 136 ± 6 | -2.42 ± 0.00 | -17.4 ± 0.1 | 45.2 ± 7.1 | 14.6 ± 1.3 | 1.9 ± 0.9 | 16.8 ± 1.9 | 1.85 ± 0.35 |
| decision filter only | 0.761 ± 0.014 | 130 ± 0 | -2.72 ± 0.15 | -18.3 ± 0.3 | 40.9 ± 9.0 | 11.3 ± 0.8 | 9.0 ± 2.4 | 13.9 ± 2.4 | 1.88 ± 0.38 |
| command reducer only | 0.768 ± 0.025 | 1 ± 0 | -2.05 ± 0.06 | -9.7 ± 0.3 | 39.0 ± 4.8 | 10.8 ± 0.4 | 3.3 ± 3.3 | 13.2 ± 1.2 | 2.22 ± 0.40 |
| reduced (both stages) | 0.753 ± 0.027 | 1 ± 0 | -2.06 ± 0.09 | -9.9 ± 0.3 | 34.8 ± 6.5 | 9.3 ± 0.3 | 6.6 ± 0.9 | 11.0 ± 0.5 | 2.22 ± 0.40 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S032.png)
