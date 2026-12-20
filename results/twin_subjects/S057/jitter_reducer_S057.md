# Jitter reducer - S057 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S057.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.762 ± 0.062 | 143 ± 8 | -2.45 ± 0.01 | -17.4 ± 0.0 | 47.8 ± 5.5 | 18.6 ± 9.5 | 3.8 ± 0.9 | 18.0 ± 4.1 | 1.37 ± 0.39 |
| decision filter only | 0.744 ± 0.059 | 105 ± 6 | -2.49 ± 0.04 | -17.6 ± 0.1 | 43.8 ± 5.4 | 13.5 ± 9.3 | 1.9 ± 1.9 | 10.1 ± 1.9 | 1.61 ± 0.35 |
| command reducer only | 0.733 ± 0.047 | 2 ± 0 | -2.08 ± 0.02 | -9.6 ± 0.1 | 42.6 ± 3.8 | 13.7 ± 7.9 | 6.6 ± 0.9 | 10.8 ± 2.2 | 1.69 ± 0.39 |
| reduced (both stages) | 0.741 ± 0.048 | 1 ± 0 | -2.05 ± 0.03 | -9.1 ± 0.1 | 38.9 ± 3.8 | 10.3 ± 8.7 | 3.3 ± 1.4 | 8.2 ± 1.9 | 1.93 ± 0.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S057.png)
