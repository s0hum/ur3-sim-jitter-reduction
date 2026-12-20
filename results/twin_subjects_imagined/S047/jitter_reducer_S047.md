# Jitter reducer - S047 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S047.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.194 ± 0.050 | 237 ± 13 | -2.43 | nan | 20.7 ± 11.7 | 79.3 ± 11.7 | 1.0 | 45.6 ± 5.1 | 1.10 ± 0.30 |
| decision filter only | 1.236 ± 0.031 | 110 ± 4 | -2.43 ± 0.00 | -17.3 | 10.8 ± 5.8 | 84.7 ± 7.5 | 0.5 ± 0.5 | 11.0 ± 0.7 | 0.76 ± 0.71 |
| command reducer only | 1.060 ± 0.072 | 1 ± 0 | -2.43 ± 0.01 | -8.2 ± 1.9 | 15.1 ± 9.6 | 62.8 ± 11.4 | 13.7 ± 2.9 | 19.8 ± 2.7 | 1.21 ± 1.19 |
| reduced (both stages) | 1.172 ± 0.019 | 0 ± 0 | -2.35 ± 0.00 | -2.4 ± 0.6 | 9.8 ± 4.2 | 78.0 ± 7.5 | 7.3 ± 0.5 | 10.5 ± 0.7 | 0.46 ± 0.46 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S047.png)
