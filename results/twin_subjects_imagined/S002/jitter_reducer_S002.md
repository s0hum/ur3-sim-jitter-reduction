# Jitter reducer - S002 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S002.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.062 ± 0.019 | 159 ± 2 | -2.50 ± 0.01 | -17.8 ± 0.1 | 36.9 ± 11.7 | 56.1 ± 8.7 | 7.8 ± 1.0 | 23.9 ± 2.0 | 1.04 ± 0.33 |
| decision filter only | 1.107 ± 0.013 | 117 ± 2 | -2.55 ± 0.07 | -17.6 ± 0.1 | 30.1 ± 9.0 | 61.9 ± 4.7 | 3.4 ± 1.5 | 13.4 ± 0.7 | 0.43 ± 0.43 |
| command reducer only | 1.026 ± 0.019 | 2 ± 0 | -2.45 ± 0.05 | -9.7 ± 0.8 | 34.3 ± 10.9 | 55.0 ± 8.0 | 13.7 ± 3.9 | 19.5 ± 0.5 | 0.95 ± 0.17 |
| reduced (both stages) | 1.093 ± 0.013 | 1 ± 0 | -2.43 ± 0.02 | -9.7 ± 0.2 | 27.8 ± 8.8 | 61.3 ± 4.2 | 5.9 ± 2.9 | 13.2 ± 0.5 | 0.70 ± 0.48 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S002.png)
