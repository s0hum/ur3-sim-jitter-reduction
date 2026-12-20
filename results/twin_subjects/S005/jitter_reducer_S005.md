# Jitter reducer - S005 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S005.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.929 ± 0.044 | 161 ± 2 | -2.53 ± 0.01 | -17.7 ± 0.0 | 34.3 ± 14.8 | 40.4 ± 9.9 | 4.4 ± 0.5 | 27.3 ± 3.9 | 1.64 ± 0.66 |
| decision filter only | 0.916 ± 0.044 | 158 ± 2 | -2.58 ± 0.00 | -18.0 ± 0.0 | 34.0 ± 14.9 | 38.6 ± 9.7 | 7.3 ± 0.5 | 26.1 ± 3.7 | 1.64 ± 0.66 |
| command reducer only | 0.894 ± 0.041 | 2 ± 0 | -2.22 ± 0.07 | -9.7 ± 0.1 | 29.8 ± 14.4 | 35.4 ± 8.6 | 7.8 ± 1.0 | 17.8 ± 2.2 | 1.87 ± 0.75 |
| reduced (both stages) | 0.884 ± 0.040 | 2 ± 0 | -2.21 ± 0.06 | -9.7 ± 0.2 | 29.8 ± 14.4 | 33.5 ± 8.1 | 7.8 ± 1.0 | 17.1 ± 2.9 | 1.87 ± 0.75 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S005.png)
