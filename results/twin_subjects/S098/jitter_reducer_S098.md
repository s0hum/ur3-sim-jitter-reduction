# Jitter reducer - S098 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S098.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.097 ± 0.048 | 211 ± 4 | -2.53 ± 0.03 | -17.7 ± 0.2 | 21.7 ± 17.8 | 67.6 ± 21.4 | 11.2 ± 0.5 | 36.6 ± 0.5 | 0.38 ± 0.02 |
| decision filter only | 1.100 ± 0.061 | 135 ± 9 | -2.46 ± 0.02 | -17.6 ± 0.1 | 20.7 ± 20.3 | 63.3 ± 23.5 | 5.9 | 16.1 ± 2.4 | 1.43 ± 0.13 |
| command reducer only | 1.022 ± 0.047 | 2 ± 0 | -2.55 ± 0.09 | -11.9 ± 0.1 | 18.8 ± 14.8 | 55.7 ± 16.6 | 18.5 ± 2.9 | 23.9 ± 1.5 | 0.48 ± 0.26 |
| reduced (both stages) | 1.081 ± 0.061 | 1 ± 0 | -2.28 ± 0.01 | -10.2 ± 0.9 | 18.2 ± 18.2 | 59.8 ± 22.1 | 9.8 | 13.9 ± 1.2 | 1.78 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S098.png)
