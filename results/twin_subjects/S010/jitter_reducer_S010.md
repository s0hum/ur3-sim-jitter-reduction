# Jitter reducer - S010 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S010.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.083 ± 0.065 | 162 ± 8 | -2.49 ± 0.01 | -17.8 ± 0.1 | 38.4 ± 27.8 | 57.9 ± 27.8 | 7.3 ± 2.4 | 21.2 ± 3.7 | 1.31 ± 0.56 |
| decision filter only | 1.064 ± 0.059 | 140 ± 5 | -2.59 ± 0.12 | -18.2 ± 0.1 | 36.0 ± 28.6 | 55.4 ± 27.4 | 11.7 ± 7.8 | 15.9 ± 1.2 | 1.35 ± 0.60 |
| command reducer only | 1.068 ± 0.049 | 3 ± 0 | -2.51 ± 0.04 | -11.6 ± 1.2 | 35.3 ± 25.4 | 57.3 ± 25.9 | 18.5 ± 2.9 | 19.8 ± 3.2 | 1.56 ± 0.52 |
| reduced (both stages) | 1.057 ± 0.043 | 2 ± 0 | -2.48 ± 0.04 | -11.4 ± 0.9 | 33.1 ± 26.3 | 55.5 ± 26.0 | 16.1 ± 6.3 | 15.9 ± 1.2 | 1.60 ± 0.56 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S010.png)
