# Jitter reducer - S071 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S071.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.929 ± 0.054 | 144 ± 4 | -2.74 ± 0.17 | -17.8 ± 0.0 | 22.3 ± 7.5 | 39.8 ± 7.4 | 9.9 ± 0.5 | 19.4 ± 1.7 | 1.56 ± 0.38 |
| decision filter only | 0.912 ± 0.063 | 111 | -2.78 ± 0.26 | -17.8 ± 0.1 | 21.0 ± 9.2 | 36.6 ± 8.8 | 6.1 ± 0.5 | 12.2 ± 0.2 | 1.13 ± 0.87 |
| command reducer only | 0.884 ± 0.061 | 2 ± 0 | -2.34 ± 0.04 | -9.7 ± 0.1 | 21.3 ± 8.1 | 35.1 ± 8.0 | 8.5 ± 1.9 | 13.0 ± 1.0 | 1.43 ± 0.83 |
| reduced (both stages) | 0.888 ± 0.064 | 1 ± 0 | -2.10 ± 0.11 | -9.4 ± 0.0 | 19.2 ± 9.7 | 32.8 ± 8.5 | 6.1 ± 0.5 | 10.1 ± 1.4 | 1.50 ± 1.10 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S071.png)
