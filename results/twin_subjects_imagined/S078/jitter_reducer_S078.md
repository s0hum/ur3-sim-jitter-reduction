# Jitter reducer - S078 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S078.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.166 ± 0.046 | 230 ± 4 | -2.46 ± 0.01 | -17.7 ± 0.3 | 31.2 ± 23.3 | 66.8 ± 24.6 | 3.9 ± 1.0 | 40.7 ± 0.2 | 0.66 ± 0.66 |
| decision filter only | 1.206 ± 0.038 | 122 ± 4 | -2.48 ± 0.05 | -17.5 ± 0.2 | 24.1 ± 23.0 | 66.3 ± 22.6 | 0.5 ± 0.5 | 11.0 ± 0.2 | 0.17 ± 0.17 |
| command reducer only | 1.049 ± 0.061 | 1 ± 0 | -2.44 ± 0.02 | -9.1 ± 0.1 | 26.6 ± 21.1 | 53.8 ± 17.7 | 14.6 ± 3.9 | 15.6 ± 1.5 | 0.97 ± 0.95 |
| reduced (both stages) | 1.158 ± 0.018 | 0 ± 0 | -2.32 ± 0.03 | -4.9 ± 3.2 | 21.1 ± 15.8 | 60.7 ± 19.4 | 11.2 ± 0.5 | 10.7 | 0.48 ± 0.48 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S078.png)
