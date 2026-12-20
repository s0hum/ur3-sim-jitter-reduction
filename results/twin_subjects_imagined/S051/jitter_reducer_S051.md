# Jitter reducer - S051 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S051.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.194 ± 0.027 | 222 ± 4 | -2.42 | nan | 19.5 ± 16.2 | 80.5 ± 16.2 | 1.0 | 42.3 ± 6.5 | 1.10 ± 1.10 |
| decision filter only | 1.147 ± 0.068 | 103 ± 8 | -2.44 ± 0.04 | -17.9 ± 0.6 | 21.2 ± 21.2 | 69.6 ± 27.8 | 1.0 | 8.7 ± 0.5 | 0.00 |
| command reducer only | 1.128 ± 0.037 | 4 ± 0 | -2.54 ± 0.01 | -11.4 ± 1.5 | 19.3 ± 16.3 | 72.3 ± 14.2 | 19.6 ± 1.4 | 32.2 ± 7.0 | 1.36 ± 1.36 |
| reduced (both stages) | 1.137 ± 0.062 | 2 ± 0 | -2.89 ± 0.48 | 5.9 ± 2.8 | 20.6 ± 20.6 | 68.5 ± 26.6 | 6.7 ± 1.9 | 8.7 ± 0.5 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S051.png)
