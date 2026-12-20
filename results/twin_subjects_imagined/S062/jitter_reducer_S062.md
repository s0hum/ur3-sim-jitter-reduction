# Jitter reducer - S062 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S062.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.851 ± 0.109 | 150 ± 9 | -2.53 ± 0.05 | -17.8 ± 0.2 | 39.1 ± 12.0 | 36.4 ± 16.0 | 11.2 ± 2.4 | 22.0 ± 3.9 | 1.95 ± 0.05 |
| decision filter only | 0.794 ± 0.092 | 127 ± 8 | -2.91 ± 0.26 | -18.3 ± 0.0 | 32.9 ± 10.3 | 26.5 ± 14.8 | 14.6 ± 2.0 | 14.9 ± 4.1 | 1.60 ± 0.64 |
| command reducer only | 0.827 ± 0.102 | 2 ± 0 | -2.18 ± 0.05 | -10.0 ± 0.1 | 34.4 ± 11.4 | 34.5 ± 14.3 | 8.3 ± 0.5 | 14.9 ± 2.7 | 2.15 ± 0.08 |
| reduced (both stages) | 0.778 ± 0.086 | 1 ± 0 | -2.17 ± 0.08 | -9.7 ± 0.3 | 28.5 ± 10.2 | 24.5 ± 13.3 | 8.3 ± 2.4 | 9.5 ± 1.2 | 1.93 ± 0.65 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S062.png)
