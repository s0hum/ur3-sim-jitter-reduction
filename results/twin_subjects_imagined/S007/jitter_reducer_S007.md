# Jitter reducer - S007 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S007.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.6, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.899 ± 0.023 | 147 ± 8 | -2.55 ± 0.00 | -17.8 ± 0.0 | 53.2 ± 2.5 | 25.0 ± 2.0 | 9.0 ± 0.5 | 23.3 ± 1.2 | 1.31 ± 0.02 |
| decision filter only | 0.844 ± 0.023 | 135 ± 5 | -2.72 ± 0.07 | -18.1 ± 0.2 | 50.3 ± 0.6 | 18.6 ± 4.2 | 19.8 ± 3.8 | 18.0 ± 1.7 | 1.59 ± 0.09 |
| command reducer only | 0.871 ± 0.015 | 2 ± 0 | -3.06 ± 0.68 | -9.6 ± 0.4 | 49.9 ± 3.2 | 25.1 ± 2.9 | 10.4 ± 2.8 | 18.0 ± 2.2 | 1.83 ± 0.01 |
| reduced (both stages) | 0.825 ± 0.018 | 1 ± 0 | -2.99 ± 0.64 | -9.3 ± 0.2 | 47.5 ± 1.4 | 18.8 ± 4.6 | 14.2 ± 3.8 | 14.6 ± 0.2 | 1.85 ± 0.03 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S007.png)
