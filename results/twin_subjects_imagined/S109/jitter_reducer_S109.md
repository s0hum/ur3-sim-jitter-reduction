# Jitter reducer - S109 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S109.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.246 ± 0.037 | 238 ± 5 | -2.45 ± 0.02 | -18.0 ± 0.1 | 19.8 ± 16.8 | 77.2 ± 14.1 | 2.0 | 44.1 ± 4.1 | 0.71 ± 0.43 |
| decision filter only | 1.265 ± 0.074 | 112 | -2.44 ± 0.01 | -17.4 ± 0.1 | 15.5 ± 15.5 | 76.3 ± 8.7 | 0.0 | 9.0 ± 0.2 | 0.45 |
| command reducer only | 1.153 ± 0.057 | 1 ± 0 | -2.25 ± 0.12 | -8.4 ± 0.4 | 11.2 ± 11.2 | 66.8 ± 8.1 | 12.7 ± 1.0 | 12.4 ± 0.2 | 0.02 |
| reduced (both stages) | 1.211 ± 0.080 | 0 ± 0 | -2.39 ± 0.12 | -4.5 ± 0.1 | 14.1 ± 14.1 | 70.4 ± 8.7 | 8.8 | 9.0 ± 0.2 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S109.png)
