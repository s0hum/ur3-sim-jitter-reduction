# Jitter reducer - S050 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S050.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.010 ± 0.002 | 193 ± 16 | -2.45 ± 0.03 | -17.4 ± 0.1 | 25.4 ± 15.3 | 41.3 ± 13.0 | 3.4 ± 1.5 | 28.8 ± 1.0 | 2.06 ± 0.21 |
| decision filter only | 1.008 ± 0.013 | 155 ± 5 | -2.46 ± 0.03 | -17.4 ± 0.1 | 24.4 ± 16.1 | 38.3 ± 13.3 | 2.4 ± 0.5 | 18.8 ± 2.7 | 2.18 ± 0.08 |
| command reducer only | 0.956 ± 0.011 | 4 ± 0 | -2.36 ± 0.11 | -12.9 ± 0.1 | 21.5 ± 12.7 | 32.2 ± 11.0 | 11.7 ± 3.9 | 21.5 ± 2.4 | 2.19 ± 0.23 |
| reduced (both stages) | 0.972 ± 0.011 | 3 ± 0 | -2.32 ± 0.06 | -12.0 ± 0.2 | 21.9 ± 15.0 | 32.0 ± 10.9 | 9.3 ± 1.5 | 16.3 ± 1.2 | 2.21 ± 0.09 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S050.png)
