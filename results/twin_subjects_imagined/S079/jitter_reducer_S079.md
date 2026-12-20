# Jitter reducer - S079 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S079.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.4, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.072 ± 0.006 | 210 ± 1 | -2.66 ± 0.09 | -18.2 ± 0.2 | 37.4 ± 8.4 | 49.7 ± 6.3 | 6.1 ± 1.4 | 40.3 ± 2.9 | 0.20 ± 0.20 |
| decision filter only | 0.978 ± 0.052 | 99 ± 2 | -2.61 ± 0.07 | -17.7 ± 0.1 | 41.2 ± 4.3 | 34.8 ± 0.9 | 3.3 ± 0.5 | 9.4 ± 1.2 | 0.14 ± 0.14 |
| command reducer only | 0.987 ± 0.002 | 2 ± 0 | -2.49 ± 0.03 | -11.0 ± 0.4 | 35.5 ± 7.7 | 43.7 ± 4.1 | 16.5 ± 0.5 | 24.5 ± 3.8 | 0.06 ± 0.06 |
| reduced (both stages) | 0.962 ± 0.062 | 1 ± 0 | -2.27 ± 0.03 | -7.6 ± 1.2 | 40.1 ± 2.7 | 34.6 ± 1.1 | 5.7 | 9.4 ± 1.2 | 0.21 ± 0.21 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S079.png)
