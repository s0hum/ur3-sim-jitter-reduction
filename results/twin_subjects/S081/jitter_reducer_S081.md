# Jitter reducer - S081 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S081.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.853 ± 0.078 | 162 ± 14 | -2.43 ± 0.01 | -17.4 ± 0.0 | 35.6 ± 6.1 | 36.5 ± 8.9 | 1.5 ± 0.5 | 27.3 ± 3.9 | 1.51 ± 0.05 |
| decision filter only | 0.843 ± 0.077 | 147 ± 18 | -2.46 ± 0.00 | -17.6 ± 0.2 | 34.2 ± 6.7 | 34.3 ± 7.5 | 2.4 ± 0.5 | 22.7 ± 5.1 | 1.58 ± 0.08 |
| command reducer only | 0.819 ± 0.068 | 2 ± 0 | -2.12 ± 0.05 | -10.3 ± 0.7 | 29.7 ± 6.5 | 31.9 ± 8.2 | 5.9 ± 1.0 | 18.3 ± 3.7 | 1.82 ± 0.07 |
| reduced (both stages) | 0.819 ± 0.065 | 2 ± 0 | -2.10 ± 0.05 | -10.1 ± 0.6 | 28.9 ± 6.9 | 29.3 ± 7.1 | 6.3 ± 1.5 | 17.3 ± 4.1 | 1.92 ± 0.08 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S081.png)
