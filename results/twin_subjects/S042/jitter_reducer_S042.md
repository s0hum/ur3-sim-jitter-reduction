# Jitter reducer - S042 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S042.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.015 ± 0.050 | 185 ± 21 | -2.59 ± 0.13 | -17.7 ± 0.2 | 27.5 ± 10.7 | 48.1 ± 17.7 | 8.8 ± 2.0 | 31.0 ± 12.4 | 2.03 ± 0.37 |
| decision filter only | 1.001 ± 0.033 | 131 ± 8 | -2.70 ± 0.16 | -17.9 ± 0.1 | 22.9 ± 12.4 | 44.6 ± 16.6 | 10.7 ± 1.0 | 15.6 ± 4.9 | 2.52 ± 0.77 |
| command reducer only | 0.969 ± 0.031 | 2 ± 0 | -2.40 ± 0.02 | -10.8 ± 0.0 | 21.8 ± 9.7 | 43.6 ± 16.1 | 12.7 ± 1.0 | 17.1 ± 6.3 | 2.27 ± 1.15 |
| reduced (both stages) | 0.987 ± 0.021 | 1 ± 0 | -2.33 ± 0.14 | -10.2 ± 0.2 | 19.2 ± 11.4 | 42.1 ± 16.2 | 10.7 ± 2.9 | 13.7 ± 4.4 | 2.37 ± 0.74 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S042.png)
