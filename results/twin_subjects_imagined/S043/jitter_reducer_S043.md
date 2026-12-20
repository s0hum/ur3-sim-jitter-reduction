# Jitter reducer - S043 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S043.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.947 ± 0.016 | 161 ± 17 | -2.51 ± 0.05 | -17.7 ± 0.3 | 44.1 ± 17.2 | 39.8 ± 13.1 | 8.3 ± 2.4 | 25.6 ± 4.6 | 1.42 ± 0.08 |
| decision filter only | 0.916 ± 0.001 | 135 ± 8 | -2.60 ± 0.07 | -18.0 ± 0.2 | 41.2 ± 16.8 | 31.8 ± 9.6 | 8.8 ± 2.9 | 17.6 ± 2.4 | 1.60 ± 0.07 |
| command reducer only | 0.918 ± 0.007 | 2 ± 0 | -2.22 ± 0.06 | -10.7 ± 0.4 | 39.7 ± 15.0 | 36.7 ± 10.3 | 8.3 ± 2.4 | 18.5 ± 2.9 | 1.85 ± 0.13 |
| reduced (both stages) | 0.901 ± 0.019 | 1 ± 0 | -2.14 ± 0.09 | -10.0 ± 0.3 | 37.4 ± 14.5 | 30.1 ± 6.8 | 6.8 ± 2.0 | 14.1 ± 2.4 | 1.96 ± 0.02 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S043.png)
