# Jitter reducer - S044 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S044.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.996 ± 0.041 | 157 ± 2 | -2.68 ± 0.01 | -17.9 ± 0.0 | 28.9 ± 11.1 | 48.3 ± 17.7 | 7.8 ± 2.9 | 22.2 ± 0.7 | 0.87 ± 0.49 |
| decision filter only | 0.963 ± 0.057 | 132 ± 2 | -2.89 ± 0.08 | -17.9 ± 0.1 | 26.9 ± 11.1 | 41.1 ± 17.6 | 8.8 ± 1.0 | 15.9 ± 0.2 | 1.28 ± 0.30 |
| command reducer only | 0.955 ± 0.035 | 2 ± 0 | -2.41 ± 0.08 | -10.4 ± 0.3 | 27.0 ± 8.9 | 42.6 ± 15.9 | 10.7 ± 2.0 | 17.3 ± 0.7 | 1.16 ± 0.46 |
| reduced (both stages) | 0.938 ± 0.051 | 1 ± 0 | -2.41 ± 0.04 | -10.1 ± 0.1 | 24.2 ± 10.0 | 37.9 ± 14.6 | 11.2 ± 1.5 | 13.7 ± 1.0 | 1.43 ± 0.48 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S044.png)
