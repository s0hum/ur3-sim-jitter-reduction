# Jitter reducer - S082 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S082.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.186 ± 0.023 | 215 ± 6 | -2.52 ± 0.10 | -18.4 | 17.8 ± 5.9 | 79.9 ± 3.5 | 3.9 ± 2.0 | 43.2 ± 0.2 | 2.35 ± 0.12 |
| decision filter only | 1.156 ± 0.013 | 130 ± 14 | -2.42 ± 0.00 | -17.3 | 16.8 ± 4.3 | 80.1 ± 3.9 | 0.5 ± 0.5 | 17.3 ± 3.7 | 1.10 ± 0.70 |
| command reducer only | 1.114 ± 0.030 | 2 ± 0 | -2.47 ± 0.03 | -11.3 ± 1.0 | 15.0 ± 5.1 | 73.6 ± 6.7 | 15.1 ± 0.5 | 28.0 ± 3.7 | 2.33 ± 0.01 |
| reduced (both stages) | 1.126 ± 0.018 | 1 ± 0 | -2.42 ± 0.01 | -6.3 ± 3.6 | 16.4 ± 3.9 | 77.3 ± 4.4 | 5.4 ± 0.5 | 17.3 ± 3.7 | 1.24 ± 0.88 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S082.png)
