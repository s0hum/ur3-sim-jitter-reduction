# Jitter reducer - S108 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S108.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.002 ± 0.010 | 153 ± 16 | -2.64 ± 0.17 | -17.5 ± 0.1 | 11.7 ± 3.7 | 51.4 ± 2.7 | 3.4 ± 0.5 | 17.3 ± 5.6 | 1.91 ± 0.70 |
| decision filter only | 0.973 ± 0.006 | 132 ± 8 | -2.83 ± 0.25 | -17.9 ± 0.0 | 11.4 ± 3.5 | 46.0 ± 2.5 | 6.3 ± 0.5 | 12.9 ± 4.1 | 1.94 ± 0.66 |
| command reducer only | 0.960 ± 0.002 | 2 ± 0 | -2.22 ± 0.01 | -11.0 ± 0.1 | 9.4 ± 3.1 | 42.6 ± 0.1 | 9.8 ± 1.0 | 13.7 ± 4.4 | 2.31 ± 0.63 |
| reduced (both stages) | 0.942 ± 0.004 | 1 ± 0 | -2.16 ± 0.03 | -10.8 ± 0.2 | 9.6 ± 3.3 | 38.9 ± 0.7 | 8.3 ± 0.5 | 10.2 ± 3.4 | 2.31 ± 0.63 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S108.png)
