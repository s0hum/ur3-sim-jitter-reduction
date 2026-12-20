# Jitter reducer - S004 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S004.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.942 ± 0.049 | 187 ± 12 | -2.51 ± 0.04 | -17.7 ± 0.1 | 23.5 ± 16.4 | 47.6 ± 15.4 | 7.3 ± 2.4 | 31.7 ± 4.4 | 1.97 ± 1.02 |
| decision filter only | 0.941 ± 0.051 | 163 ± 2 | -2.49 ± 0.05 | -17.7 ± 0.2 | 21.8 ± 16.9 | 46.4 ± 15.8 | 6.8 ± 2.9 | 24.4 ± 1.0 | 2.26 ± 1.20 |
| command reducer only | 0.879 ± 0.039 | 2 ± 0 | -2.16 ± 0.04 | -11.4 ± 0.2 | 18.3 ± 14.9 | 38.0 ± 11.7 | 10.2 ± 1.5 | 19.5 ± 1.0 | 2.29 ± 1.15 |
| reduced (both stages) | 0.894 ± 0.048 | 2 ± 0 | -2.15 ± 0.06 | -11.3 ± 0.2 | 17.7 ± 15.5 | 38.7 ± 13.2 | 10.2 ± 0.5 | 18.0 ± 1.0 | 2.37 ± 1.07 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S004.png)
