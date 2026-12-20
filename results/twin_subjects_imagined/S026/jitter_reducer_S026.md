# Jitter reducer - S026 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S026.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.133 ± 0.077 | 193 ± 14 | -2.59 ± 0.14 | -18.4 ± 0.5 | 28.4 ± 27.4 | 66.0 ± 32.2 | 5.4 ± 1.5 | 24.9 ± 4.9 | 0.22 ± 0.22 |
| decision filter only | 1.083 ± 0.097 | 155 ± 18 | -2.78 ± 0.28 | -18.1 ± 0.1 | 25.2 ± 25.2 | 58.3 ± 33.0 | 9.8 ± 2.9 | 16.1 ± 4.9 | 0.70 |
| command reducer only | 1.033 ± 0.054 | 1 ± 0 | -2.41 ± 0.15 | -7.1 ± 0.7 | 21.3 ± 21.3 | 52.0 ± 24.3 | 11.7 ± 2.0 | 8.8 ± 1.5 | 1.46 |
| reduced (both stages) | 1.025 ± 0.062 | 0 ± 0 | -2.40 ± 0.10 | -7.0 ± 0.7 | 20.1 ± 20.1 | 50.0 ± 24.3 | 12.7 ± 1.0 | 7.3 ± 1.0 | 1.58 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S026.png)
