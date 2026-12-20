# Jitter reducer - S008 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S008.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.890 ± 0.096 | 146 ± 4 | -2.61 ± 0.09 | -17.8 ± 0.0 | 23.1 ± 15.6 | 30.6 ± 13.7 | 4.4 ± 1.5 | 18.0 ± 1.5 | 2.19 ± 0.43 |
| decision filter only | 0.889 ± 0.097 | 146 ± 5 | -2.61 ± 0.09 | -17.8 ± 0.0 | 23.1 ± 15.6 | 30.6 ± 13.7 | 4.9 ± 2.0 | 18.0 ± 1.5 | 2.19 ± 0.43 |
| command reducer only | 0.856 ± 0.090 | 2 ± 0 | -2.14 ± 0.02 | -9.7 ± 0.1 | 19.1 ± 14.9 | 24.7 ± 12.3 | 6.3 ± 0.5 | 10.7 ± 2.4 | 2.79 ± 0.17 |
| reduced (both stages) | 0.855 ± 0.091 | 2 ± 0 | -2.14 ± 0.02 | -9.7 ± 0.1 | 19.1 ± 14.9 | 24.7 ± 12.3 | 5.9 | 10.5 ± 2.2 | 2.79 ± 0.17 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S008.png)
