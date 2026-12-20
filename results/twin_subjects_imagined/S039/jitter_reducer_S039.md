# Jitter reducer - S039 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S039.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.191 ± 0.003 | 200 ± 8 | -2.65 ± 0.03 | -18.4 ± 0.1 | 19.4 ± 0.3 | 71.3 ± 0.9 | 11.2 ± 2.4 | 39.5 ± 2.9 | 1.02 ± 0.22 |
| decision filter only | 1.115 ± 0.061 | 100 ± 14 | -2.67 ± 0.24 | -17.5 | 21.2 ± 0.2 | 60.8 ± 0.1 | 3.9 ± 2.0 | 9.0 ± 2.2 | 0.00 |
| command reducer only | 1.061 ± 0.008 | 1 ± 0 | -2.28 ± 0.01 | -8.3 ± 0.4 | 18.4 ± 0.4 | 61.0 ± 1.4 | 13.2 ± 0.5 | 20.2 ± 2.7 | 0.00 |
| reduced (both stages) | 1.053 ± 0.067 | 0 ± 0 | -2.12 ± 0.06 | -5.8 ± 1.0 | 22.0 ± 0.8 | 53.0 ± 1.1 | 3.9 ± 2.0 | 9.0 ± 2.2 | 0.27 ± 0.27 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S039.png)
