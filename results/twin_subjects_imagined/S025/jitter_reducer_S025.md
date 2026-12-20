# Jitter reducer - S025 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S025.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.007 ± 0.142 | 173 ± 7 | -2.41 ± 0.00 | -17.4 ± 0.0 | 36.1 ± 35.5 | 54.8 ± 36.9 | 6.8 ± 1.0 | 20.5 ± 2.0 | 1.66 ± 1.66 |
| decision filter only | 0.977 ± 0.126 | 146 ± 3 | -2.57 ± 0.12 | -17.9 ± 0.2 | 35.4 ± 35.0 | 48.8 ± 31.6 | 11.7 ± 2.0 | 16.1 ± 0.5 | 1.33 ± 1.33 |
| command reducer only | 0.948 ± 0.150 | 2 ± 0 | -2.38 ± 0.04 | -10.1 ± 1.5 | 33.7 ± 33.7 | 46.1 ± 33.6 | 14.6 | 14.4 ± 0.7 | 0.08 |
| reduced (both stages) | 0.932 ± 0.136 | 2 ± 0 | -2.35 ± 0.03 | -9.8 ± 1.2 | 33.2 ± 33.2 | 43.2 ± 31.0 | 14.1 ± 0.5 | 13.4 ± 0.2 | 0.08 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S025.png)
