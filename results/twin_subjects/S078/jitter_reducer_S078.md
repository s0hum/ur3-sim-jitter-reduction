# Jitter reducer - S078 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S078.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.110 ± 0.023 | 199 ± 10 | -2.62 ± 0.10 | -17.7 ± 0.0 | 24.1 ± 13.0 | 61.5 ± 18.3 | 4.4 ± 0.5 | 38.0 ± 2.4 | 1.05 ± 0.85 |
| decision filter only | 1.100 ± 0.018 | 148 ± 2 | -2.57 ± 0.13 | -17.4 ± 0.0 | 23.6 ± 13.6 | 59.4 ± 18.2 | 3.9 ± 1.0 | 20.5 | 1.23 ± 0.52 |
| command reducer only | 1.042 ± 0.014 | 2 ± 0 | -2.53 ± 0.04 | -10.9 ± 0.2 | 22.3 ± 12.0 | 52.7 ± 14.6 | 16.1 ± 0.5 | 24.4 ± 1.0 | 1.54 ± 1.01 |
| reduced (both stages) | 1.064 ± 0.018 | 2 ± 0 | -2.36 ± 0.01 | -10.7 ± 0.5 | 22.8 ± 13.1 | 55.4 ± 16.3 | 12.2 ± 1.5 | 20.5 | 0.60 ± 0.60 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S078.png)
