# Jitter reducer - S018 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S018.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.991 ± 0.061 | 202 ± 4 | -2.49 ± 0.01 | -17.6 ± 0.1 | 44.7 ± 19.6 | 48.1 ± 17.7 | 9.3 ± 1.5 | 35.1 ± 5.9 | 0.21 ± 0.01 |
| decision filter only | 0.928 ± 0.044 | 163 ± 1 | -2.78 ± 0.21 | -18.4 ± 0.3 | 42.0 ± 20.3 | 37.7 ± 13.0 | 15.1 ± 0.5 | 22.7 ± 3.2 | 0.42 ± 0.17 |
| command reducer only | 0.930 ± 0.062 | 4 ± 0 | -2.43 ± 0.04 | -12.6 ± 0.2 | 41.3 ± 18.7 | 42.0 ± 17.4 | 19.5 ± 1.0 | 29.0 ± 6.6 | 0.48 ± 0.10 |
| reduced (both stages) | 0.887 ± 0.047 | 3 ± 0 | -2.41 ± 0.02 | -11.2 ± 0.4 | 40.3 ± 19.8 | 34.7 ± 13.7 | 19.0 ± 1.5 | 18.8 ± 4.6 | 0.77 ± 0.29 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S018.png)
