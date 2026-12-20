# Jitter reducer - S031 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S031.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.979 ± 0.011 | 170 ± 5 | -2.88 ± 0.12 | -17.9 ± 0.2 | 21.5 ± 8.8 | 43.4 ± 3.0 | 11.2 ± 0.5 | 25.4 ± 1.0 | 1.70 ± 0.40 |
| decision filter only | 0.934 ± 0.010 | 124 ± 0 | -3.15 ± 0.09 | -18.1 ± 0.0 | 16.7 ± 8.0 | 34.6 ± 4.7 | 10.2 ± 3.4 | 14.6 ± 1.0 | 1.78 ± 0.35 |
| command reducer only | 0.937 ± 0.002 | 2 ± 0 | -2.48 ± 0.06 | -10.4 ± 0.0 | 18.0 ± 6.9 | 39.4 ± 1.9 | 10.7 | 17.1 ± 2.4 | 1.98 ± 0.18 |
| reduced (both stages) | 0.912 ± 0.001 | 1 ± 0 | -2.67 ± 0.25 | -10.0 ± 0.4 | 15.1 ± 6.4 | 33.2 ± 4.0 | 9.8 | 13.2 ± 1.0 | 2.10 ± 0.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S031.png)
