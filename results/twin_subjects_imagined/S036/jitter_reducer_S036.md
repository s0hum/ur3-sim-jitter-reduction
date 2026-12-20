# Jitter reducer - S036 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S036.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.051 ± 0.008 | 206 ± 7 | -2.53 ± 0.07 | -17.8 ± 0.1 | 20.5 ± 11.0 | 59.4 ± 8.5 | 6.8 ± 2.0 | 39.3 ± 1.2 | 2.00 ± 0.44 |
| decision filter only | 1.022 ± 0.017 | 144 ± 11 | -2.83 ± 0.35 | -17.7 ± 0.2 | 17.4 ± 11.5 | 52.1 ± 6.4 | 2.9 ± 1.0 | 20.2 ± 3.2 | 2.33 ± 0.33 |
| command reducer only | 1.001 ± 0.011 | 4 ± 0 | -2.39 ± 0.03 | -12.4 ± 0.3 | 16.1 ± 7.8 | 53.3 ± 6.5 | 16.1 ± 0.5 | 32.9 ± 0.2 | 1.58 ± 0.38 |
| reduced (both stages) | 1.003 ± 0.026 | 3 ± 0 | -2.38 ± 0.07 | -11.3 ± 0.1 | 14.2 ± 8.5 | 48.1 ± 4.1 | 7.8 | 19.8 ± 2.7 | 2.09 ± 0.31 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S036.png)
