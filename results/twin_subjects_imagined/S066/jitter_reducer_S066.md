# Jitter reducer - S066 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S066.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.073 ± 0.024 | 179 ± 18 | -2.69 ± 0.04 | -18.1 ± 0.1 | 23.6 ± 5.8 | 57.2 ± 5.4 | 9.9 ± 3.3 | 28.1 ± 3.1 | 0.93 ± 0.43 |
| decision filter only | 1.067 ± 0.021 | 177 ± 14 | -2.73 ± 0.00 | -18.1 ± 0.1 | 23.1 ± 6.3 | 56.4 ± 4.5 | 12.8 ± 4.3 | 26.9 ± 1.9 | 0.58 ± 0.08 |
| command reducer only | 1.003 ± 0.017 | 1 ± 0 | -2.29 ± 0.04 | -8.8 ± 1.1 | 21.4 ± 5.4 | 50.1 ± 3.7 | 11.8 ± 5.2 | 16.3 ± 0.5 | 0.74 ± 0.36 |
| reduced (both stages) | 0.999 ± 0.017 | 1 ± 0 | -2.28 ± 0.03 | -8.8 ± 1.0 | 21.2 ± 5.6 | 50.0 ± 3.5 | 12.3 ± 4.7 | 15.8 | 0.74 ± 0.36 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S066.png)
