# Jitter reducer - S082 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S082.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.216 ± 0.016 | 117 ± 22 | -2.42 ± 0.01 | -17.5 ± 0.2 | 23.8 ± 22.3 | 75.4 ± 23.0 | 1.5 ± 0.5 | 9.5 ± 3.2 | 0.68 ± 0.68 |
| decision filter only | 1.222 ± 0.016 | 79 ± 3 | -2.43 ± 0.00 | -17.3 | 23.0 ± 22.8 | 76.4 ± 23.2 | 1.5 ± 0.5 | 4.1 ± 0.2 | 0.00 |
| command reducer only | 1.189 ± 0.007 | 1 ± 0 | -2.41 ± 0.01 | 9.8 ± 5.7 | 22.9 ± 20.8 | 71.7 ± 23.1 | 6.3 ± 3.4 | 6.6 ± 1.2 | 0.76 ± 0.76 |
| reduced (both stages) | 1.208 ± 0.015 | 1 ± 0 | -2.41 ± 0.01 | 23.3 ± 2.4 | 23.0 ± 23.0 | 74.3 ± 22.6 | 3.4 ± 0.5 | 2.7 ± 0.7 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S082.png)
