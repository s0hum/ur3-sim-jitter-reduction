# Jitter reducer - S012 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S012.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.112 ± 0.063 | 163 ± 27 | -2.50 ± 0.07 | -17.6 ± 0.2 | 33.4 ± 32.2 | 61.3 ± 28.6 | 4.4 ± 0.5 | 16.8 ± 5.6 | 1.45 ± 0.05 |
| decision filter only | 1.116 ± 0.062 | 149 ± 13 | -2.52 ± 0.09 | -17.5 ± 0.2 | 32.8 ± 32.4 | 61.9 ± 28.8 | 5.4 ± 1.5 | 13.7 ± 2.4 | 1.83 ± 0.17 |
| command reducer only | 1.079 ± 0.034 | 2 ± 0 | -2.47 ± 0.01 | -10.0 ± 2.6 | 30.3 ± 29.0 | 57.3 ± 24.4 | 18.0 ± 4.4 | 14.1 ± 2.9 | 1.86 ± 0.02 |
| reduced (both stages) | 1.092 ± 0.043 | 2 ± 0 | -2.49 ± 0.03 | -9.9 ± 2.1 | 29.5 ± 29.5 | 59.5 ± 25.9 | 15.1 ± 1.5 | 11.7 ± 1.5 | 2.14 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S012.png)
