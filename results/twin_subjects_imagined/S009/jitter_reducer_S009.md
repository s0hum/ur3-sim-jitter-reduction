# Jitter reducer - S009 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S009.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 2}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.057 ± 0.017 | 176 ± 6 | -3.81 ± 0.28 | -18.1 ± 0.2 | 11.0 ± 9.4 | 50.1 ± 15.2 | 15.6 ± 5.9 | 22.7 ± 3.7 | 1.40 ± 1.40 |
| decision filter only | 1.001 ± 0.068 | 101 ± 8 | -2.60 ± 0.08 | -17.7 ± 0.0 | 9.4 ± 8.5 | 43.0 ± 22.3 | 6.3 ± 1.5 | 7.3 ± 0.5 | 2.33 ± 1.23 |
| command reducer only | 0.961 ± 0.048 | 0 ± 0 | -2.57 ± 0.22 | -8.6 ± 0.1 | 8.3 ± 8.0 | 40.2 ± 17.3 | 12.7 ± 1.0 | 9.3 ± 2.0 | 2.48 ± 1.46 |
| reduced (both stages) | 0.953 ± 0.066 | 0 ± 0 | -2.22 ± 0.15 | -7.4 ± 0.1 | 7.1 ± 7.1 | 40.7 ± 22.8 | 9.3 ± 1.5 | 7.1 ± 0.7 | 1.97 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S009.png)
