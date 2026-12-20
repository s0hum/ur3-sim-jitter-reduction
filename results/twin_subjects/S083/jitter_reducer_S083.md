# Jitter reducer - S083 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S083.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.784 ± 0.013 | 136 ± 10 | -2.46 ± 0.04 | -17.5 ± 0.0 | 38.1 ± 4.4 | 19.6 ± 7.9 | 0.9 | 18.0 ± 2.2 | 1.84 ± 0.24 |
| decision filter only | 0.783 ± 0.023 | 119 ± 6 | -2.43 ± 0.01 | -17.6 ± 0.0 | 35.7 ± 4.0 | 18.2 ± 8.5 | 2.4 ± 1.4 | 14.9 ± 1.4 | 1.94 ± 0.18 |
| command reducer only | 0.773 ± 0.011 | 1 ± 0 | -2.10 ± 0.02 | -9.7 ± 0.2 | 31.8 ± 2.3 | 15.3 ± 6.1 | 3.8 ± 0.9 | 13.0 ± 0.5 | 2.14 ± 0.27 |
| reduced (both stages) | 0.782 ± 0.018 | 1 ± 0 | -2.06 ± 0.02 | -9.6 ± 0.2 | 29.2 ± 2.0 | 15.1 ± 7.0 | 3.3 ± 0.5 | 10.3 ± 2.2 | 2.20 ± 0.28 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S083.png)
