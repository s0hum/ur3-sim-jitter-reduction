# Jitter reducer - S040 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S040.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.201 ± 0.004 | 201 ± 26 | -2.51 ± 0.05 | -18.2 ± 0.2 | 24.9 ± 21.7 | 72.3 ± 23.4 | 5.9 ± 1.0 | 29.0 ± 7.6 | 1.12 ± 1.12 |
| decision filter only | 1.198 ± 0.002 | 199 ± 26 | -2.52 ± 0.04 | -18.2 ± 0.2 | 24.9 ± 21.7 | 71.8 ± 23.0 | 6.3 ± 1.5 | 28.5 ± 7.6 | 1.12 ± 1.12 |
| command reducer only | 1.132 ± 0.007 | 1 ± 0 | -2.44 ± 0.06 | -3.5 ± 0.3 | 24.7 ± 21.1 | 64.8 ± 21.0 | 15.1 ± 1.5 | 14.1 ± 3.4 | 1.49 ± 1.49 |
| reduced (both stages) | 1.133 ± 0.007 | 1 ± 0 | -2.45 ± 0.06 | -3.5 ± 0.3 | 24.7 ± 21.1 | 64.8 ± 21.0 | 14.6 ± 1.0 | 14.1 ± 3.4 | 1.49 ± 1.49 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S040.png)
