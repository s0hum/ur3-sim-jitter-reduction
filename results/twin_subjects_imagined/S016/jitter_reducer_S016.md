# Jitter reducer - S016 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S016.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.085 ± 0.020 | 202 ± 14 | -2.49 ± 0.05 | -17.8 ± 0.0 | 21.8 ± 1.2 | 68.0 ± 6.7 | 11.2 ± 1.5 | 37.3 ± 6.1 | 0.97 ± 0.81 |
| decision filter only | 1.079 ± 0.035 | 103 ± 1 | -2.54 ± 0.16 | -17.5 ± 0.1 | 14.1 ± 3.2 | 59.9 ± 10.9 | 2.4 ± 0.5 | 10.2 ± 0.5 | 1.18 ± 0.28 |
| command reducer only | 0.959 ± 0.003 | 1 ± 0 | -2.23 ± 0.06 | -8.4 ± 0.2 | 14.3 ± 1.4 | 51.4 ± 5.3 | 16.6 | 18.5 ± 2.0 | 2.11 ± 0.26 |
| reduced (both stages) | 1.054 ± 0.031 | 0 ± 0 | -2.32 ± 0.07 | -6.2 ± 0.9 | 12.6 ± 0.5 | 56.1 ± 9.3 | 5.4 ± 2.4 | 10.2 ± 0.5 | 0.83 ± 0.83 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S016.png)
