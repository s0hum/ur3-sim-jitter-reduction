# Jitter reducer - S048 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S048.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.040 ± 0.103 | 123 ± 23 | -2.52 ± 0.09 | -17.6 ± 0.1 | 35.0 ± 35.0 | 57.2 ± 34.5 | 10.2 ± 0.5 | 8.0 ± 4.1 | 0.70 |
| decision filter only | 1.039 ± 0.102 | 114 ± 21 | -2.48 ± 0.06 | -17.5 ± 0.1 | 34.0 ± 34.0 | 57.2 ± 34.5 | 7.8 ± 1.0 | 7.1 ± 3.2 | 0.96 |
| command reducer only | 1.031 ± 0.099 | 2 ± 0 | -2.47 ± 0.02 | -7.1 ± 1.5 | 32.2 ± 32.2 | 56.6 ± 34.1 | 15.1 ± 0.5 | 6.6 ± 3.7 | 1.30 |
| reduced (both stages) | 1.033 ± 0.096 | 2 ± 0 | -2.44 ± 0.01 | -7.4 ± 1.2 | 31.4 ± 31.4 | 56.7 ± 33.9 | 12.2 ± 0.5 | 6.6 ± 3.7 | 1.30 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S048.png)
