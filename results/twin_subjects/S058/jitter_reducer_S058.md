# Jitter reducer - S058 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S058.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.014 ± 0.027 | 181 ± 18 | -2.47 ± 0.04 | -17.6 ± 0.3 | 31.8 ± 31.8 | 43.8 ± 19.1 | 6.8 ± 3.9 | 20.2 ± 2.2 | 0.76 |
| decision filter only | 1.014 ± 0.024 | 149 ± 9 | -2.47 ± 0.01 | -17.6 ± 0.2 | 31.4 ± 31.4 | 41.2 ± 17.5 | 3.4 ± 2.4 | 14.4 ± 0.2 | 0.86 |
| command reducer only | 0.956 ± 0.010 | 2 ± 0 | -2.27 ± 0.11 | -12.0 ± 0.3 | 28.1 ± 28.1 | 33.4 ± 14.4 | 15.1 ± 4.4 | 14.9 ± 0.7 | 1.08 |
| reduced (both stages) | 0.978 ± 0.012 | 2 ± 0 | -2.22 ± 0.17 | -10.2 ± 1.2 | 28.3 ± 28.3 | 34.6 ± 14.1 | 13.2 ± 3.4 | 13.4 ± 0.7 | 1.18 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S058.png)
