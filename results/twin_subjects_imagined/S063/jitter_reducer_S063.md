# Jitter reducer - S063 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S063.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.3 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.178 ± 0.030 | 190 ± 42 | -2.47 ± 0.00 | -18.0 ± 0.0 | 17.2 ± 14.8 | 81.2 ± 14.8 | 5.4 ± 2.4 | 33.9 ± 17.3 | 1.09 ± 0.59 |
| decision filter only | 1.074 ± 0.120 | 57 ± 2 | -2.53 ± 0.04 | -17.4 ± 0.0 | 4.4 ± 4.4 | 58.0 ± 32.8 | 3.9 ± 2.0 | 2.4 ± 0.5 | 2.10 |
| command reducer only | 1.119 ± 0.039 | 0 ± 0 | -2.34 ± 0.08 | -5.3 ± 2.5 | 12.0 ± 9.6 | 75.0 ± 11.5 | 8.8 ± 2.9 | 12.0 ± 5.6 | 1.09 ± 0.45 |
| reduced (both stages) | 1.073 ± 0.111 | 0 ± 0 | -2.19 ± 0.24 | 0.2 ± 7.1 | 3.5 ± 3.5 | 58.5 ± 26.8 | 3.9 ± 2.0 | 2.4 ± 0.5 | 3.14 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S063.png)
