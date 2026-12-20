# Jitter reducer - S073 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S073.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.995 ± 0.012 | 165 ± 12 | -2.58 ± 0.11 | -17.6 ± 0.1 | 37.9 ± 5.5 | 32.7 ± 4.2 | 4.9 ± 2.9 | 21.5 ± 6.3 | 1.54 ± 0.26 |
| decision filter only | 0.926 ± 0.031 | 120 ± 11 | -2.79 ± 0.29 | -17.8 ± 0.3 | 36.2 ± 4.5 | 21.9 ± 0.1 | 7.3 ± 0.5 | 10.7 ± 3.4 | 1.47 ± 0.03 |
| command reducer only | 0.962 ± 0.008 | 3 ± 0 | -2.39 ± 0.02 | -9.9 ± 2.0 | 33.7 ± 5.0 | 28.1 ± 4.5 | 11.7 ± 1.9 | 16.6 ± 6.8 | 1.45 ± 0.03 |
| reduced (both stages) | 0.911 ± 0.028 | 2 ± 0 | -2.37 ± 0.13 | -6.9 ± 0.2 | 33.9 ± 4.1 | 20.1 ± 0.3 | 10.7 ± 1.9 | 9.3 ± 3.9 | 1.67 ± 0.05 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S073.png)
