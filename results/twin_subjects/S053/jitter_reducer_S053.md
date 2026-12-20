# Jitter reducer - S053 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S053.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.070 ± 0.010 | 215 ± 2 | -2.43 ± 0.00 | -17.3 ± 0.0 | 49.6 ± 6.1 | 39.7 ± 0.8 | 4.4 ± 1.5 | 34.9 ± 2.7 | 0.58 ± 0.40 |
| decision filter only | 1.057 ± 0.013 | 164 ± 2 | -2.50 ± 0.00 | -17.8 ± 0.3 | 49.8 ± 8.0 | 36.5 ± 2.0 | 4.4 ± 1.5 | 20.2 ± 1.2 | 0.53 ± 0.53 |
| command reducer only | 0.983 ± 0.012 | 2 ± 0 | -2.39 ± 0.02 | -11.6 ± 0.1 | 45.5 ± 7.2 | 32.9 ± 1.2 | 22.0 ± 1.5 | 22.7 ± 4.1 | 0.65 ± 0.02 |
| reduced (both stages) | 1.009 ± 0.011 | 2 ± 0 | -2.39 ± 0.03 | -10.4 ± 0.5 | 46.5 ± 9.5 | 32.9 ± 2.1 | 17.6 ± 2.9 | 17.6 ± 1.5 | 0.48 ± 0.48 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S053.png)
