# Jitter reducer - S013 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S013.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.910 ± 0.008 | 193 ± 5 | -2.65 ± 0.14 | -17.9 ± 0.0 | 38.2 ± 6.1 | 35.5 ± 3.2 | 8.8 ± 1.0 | 38.3 ± 1.7 | 1.34 ± 0.04 |
| decision filter only | 0.861 ± 0.008 | 130 ± 9 | -2.82 ± 0.39 | -17.9 ± 0.2 | 36.1 ± 9.6 | 24.7 ± 0.4 | 7.3 ± 3.4 | 16.6 ± 3.9 | 1.55 ± 0.05 |
| command reducer only | 0.813 ± 0.019 | 1 ± 0 | -2.20 ± 0.16 | -9.5 ± 0.3 | 35.1 ± 7.3 | 27.8 ± 1.9 | 14.1 ± 2.4 | 23.9 ± 2.0 | 1.25 ± 0.51 |
| reduced (both stages) | 0.834 ± 0.006 | 1 ± 0 | -1.98 ± 0.12 | -8.9 ± 0.0 | 32.0 ± 9.0 | 22.4 ± 2.2 | 8.3 ± 2.4 | 13.9 ± 3.7 | 2.02 ± 0.06 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S013.png)
