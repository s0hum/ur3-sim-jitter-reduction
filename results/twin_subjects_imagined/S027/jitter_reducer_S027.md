# Jitter reducer - S027 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S027.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.210 ± 0.003 | 219 ± 3 | -2.44 ± 0.01 | -18.2 ± 0.2 | 29.8 ± 3.8 | 69.2 ± 4.4 | 3.4 ± 2.4 | 45.1 ± 0.2 | 0.69 ± 0.24 |
| decision filter only | 1.201 ± 0.014 | 110 ± 4 | -2.43 ± 0.00 | -17.3 | 28.0 ± 9.1 | 65.8 ± 6.9 | 1.0 ± 1.0 | 10.7 | 0.93 ± 0.83 |
| command reducer only | 1.099 ± 0.015 | 1 ± 0 | -2.26 ± 0.00 | -8.4 ± 0.1 | 26.8 ± 4.7 | 58.1 ± 3.3 | 9.8 ± 3.9 | 18.3 ± 2.2 | 1.12 ± 0.74 |
| reduced (both stages) | 1.153 ± 0.028 | 0 ± 0 | -2.26 ± 0.05 | -7.2 ± 1.0 | 24.6 ± 8.8 | 58.7 ± 8.4 | 4.4 ± 1.5 | 10.7 | 1.63 ± 0.79 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S027.png)
