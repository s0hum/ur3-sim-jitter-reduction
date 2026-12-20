# Jitter reducer - S050 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S050.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.081 ± 0.044 | 187 ± 2 | -2.48 ± 0.02 | -17.7 ± 0.1 | 23.1 ± 20.2 | 56.8 ± 12.7 | 5.9 ± 2.9 | 26.8 ± 0.5 | 2.29 ± 0.97 |
| decision filter only | 1.088 ± 0.053 | 152 ± 5 | -2.46 ± 0.02 | -17.5 ± 0.1 | 21.9 ± 19.2 | 55.0 ± 10.5 | 1.5 ± 0.5 | 17.3 ± 0.2 | 2.14 ± 1.14 |
| command reducer only | 1.044 ± 0.050 | 3 ± 0 | -2.40 ± 0.00 | -11.8 ± 0.8 | 19.1 ± 17.7 | 48.0 ± 7.7 | 12.7 ± 2.9 | 19.8 ± 0.2 | 2.36 ± 0.96 |
| reduced (both stages) | 1.070 ± 0.061 | 3 ± 0 | -2.33 ± 0.05 | -9.2 ± 2.6 | 18.4 ± 17.0 | 47.8 ± 5.8 | 8.8 ± 2.9 | 13.4 ± 1.7 | 2.34 ± 1.34 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S050.png)
