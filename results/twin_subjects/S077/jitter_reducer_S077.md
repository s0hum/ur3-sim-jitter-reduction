# Jitter reducer - S077 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S077.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.997 ± 0.065 | 179 ± 4 | -2.45 ± 0.03 | -17.3 ± 0.1 | 33.8 ± 24.9 | 49.9 ± 23.5 | 3.4 ± 0.5 | 25.4 ± 1.0 | 1.20 ± 0.10 |
| decision filter only | 1.003 ± 0.057 | 162 ± 4 | -2.45 ± 0.03 | -17.3 ± 0.1 | 32.6 ± 24.0 | 49.9 ± 23.1 | 3.4 ± 0.5 | 19.3 ± 0.2 | 1.33 ± 0.07 |
| command reducer only | 0.953 ± 0.054 | 2 ± 0 | -2.32 ± 0.02 | -10.6 ± 0.2 | 27.8 ± 20.1 | 42.8 ± 20.6 | 9.3 ± 0.5 | 13.4 ± 1.7 | 1.67 ± 0.05 |
| reduced (both stages) | 0.971 ± 0.046 | 2 ± 0 | -2.26 ± 0.01 | -10.5 ± 0.2 | 27.2 ± 19.2 | 42.7 ± 20.0 | 8.8 | 12.0 ± 1.7 | 1.66 ± 0.03 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S077.png)
