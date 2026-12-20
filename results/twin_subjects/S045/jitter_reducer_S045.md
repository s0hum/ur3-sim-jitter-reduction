# Jitter reducer - S045 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S045.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.820 ± 0.041 | 138 ± 8 | -2.55 ± 0.14 | -17.8 ± 0.2 | 22.7 ± 22.7 | 23.8 ± 12.6 | 2.4 ± 0.5 | 13.2 ± 2.0 | 1.96 |
| decision filter only | 0.813 ± 0.042 | 133 ± 7 | -2.57 ± 0.14 | -17.8 ± 0.2 | 22.6 ± 22.6 | 22.9 ± 12.1 | 2.0 | 12.4 ± 2.7 | 1.96 |
| command reducer only | 0.800 ± 0.025 | 3 ± 0 | -2.11 ± 0.04 | -12.1 ± 0.7 | 19.6 ± 19.6 | 18.7 ± 9.5 | 5.9 ± 2.0 | 10.2 | 2.18 |
| reduced (both stages) | 0.796 ± 0.026 | 2 ± 0 | -2.11 ± 0.04 | -11.8 ± 0.7 | 19.4 ± 19.4 | 18.4 ± 9.5 | 4.9 ± 2.0 | 9.5 ± 0.7 | 2.18 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S045.png)
