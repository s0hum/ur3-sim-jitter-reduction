# Jitter reducer - S033 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S033.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.002 ± 0.023 | 176 ± 14 | -2.47 ± 0.01 | -17.4 ± 0.1 | 15.3 ± 14.9 | 46.5 ± 18.2 | 2.4 ± 1.5 | 22.0 ± 3.4 | 2.32 ± 0.54 |
| decision filter only | 1.002 ± 0.023 | 176 ± 14 | -2.47 ± 0.01 | -17.4 ± 0.1 | 15.3 ± 14.9 | 46.5 ± 18.2 | 2.4 ± 1.5 | 22.0 ± 3.4 | 2.32 ± 0.54 |
| command reducer only | 0.979 ± 0.020 | 2 ± 0 | -2.21 ± 0.01 | -11.7 ± 0.1 | 11.0 ± 11.0 | 36.4 ± 14.0 | 11.7 ± 2.9 | 13.4 ± 1.7 | 2.38 |
| reduced (both stages) | 0.979 ± 0.020 | 2 ± 0 | -2.21 ± 0.01 | -11.7 ± 0.1 | 11.0 ± 11.0 | 36.4 ± 14.0 | 11.7 ± 2.9 | 13.4 ± 1.7 | 2.38 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S033.png)
