# Jitter reducer - S040 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S040.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.036 ± 0.042 | 151 ± 34 | -2.61 ± 0.18 | -17.6 ± 0.0 | 12.3 ± 1.0 | 53.6 ± 22.8 | 5.9 | 20.0 ± 7.8 | 1.50 ± 0.19 |
| decision filter only | 1.034 ± 0.039 | 131 ± 34 | -2.60 ± 0.14 | -17.7 ± 0.1 | 11.6 ± 1.3 | 52.9 ± 22.5 | 4.4 ± 0.5 | 14.1 ± 8.8 | 1.01 ± 0.25 |
| command reducer only | 1.016 ± 0.045 | 2 ± 0 | -2.32 ± 0.13 | -10.9 ± 0.3 | 10.8 ± 2.6 | 49.3 ± 22.1 | 8.8 ± 2.0 | 11.0 ± 6.1 | 1.23 ± 1.23 |
| reduced (both stages) | 1.013 ± 0.040 | 2 ± 0 | -2.19 ± 0.24 | -10.7 ± 0.5 | 10.6 ± 2.8 | 47.8 ± 21.4 | 7.8 ± 1.0 | 10.2 ± 4.9 | 1.35 ± 1.35 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S040.png)
