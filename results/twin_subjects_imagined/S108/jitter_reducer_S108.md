# Jitter reducer - S108 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S108.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.083 ± 0.027 | 179 ± 1 | -2.61 ± 0.11 | -18.1 ± 0.1 | 31.6 ± 24.5 | 56.2 ± 18.4 | 6.8 ± 1.0 | 26.6 ± 2.2 | 1.45 ± 1.22 |
| decision filter only | 1.020 ± 0.058 | 105 ± 0 | -2.55 ± 0.06 | -17.9 ± 0.0 | 26.3 ± 24.0 | 46.7 ± 22.4 | 7.3 ± 3.4 | 9.5 ± 0.7 | 1.73 ± 1.12 |
| command reducer only | 0.981 ± 0.023 | 0 ± 0 | -2.24 ± 0.09 | -8.3 ± 0.1 | 28.8 ± 22.4 | 48.4 ± 15.6 | 11.7 ± 3.9 | 12.9 ± 0.7 | 1.05 ± 0.57 |
| reduced (both stages) | 1.003 ± 0.041 | 0 ± 0 | -2.14 ± 0.01 | -7.2 ± 0.0 | 22.1 ± 21.9 | 46.4 ± 20.0 | 6.8 ± 2.0 | 7.3 ± 1.5 | 2.58 ± 1.38 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S108.png)
