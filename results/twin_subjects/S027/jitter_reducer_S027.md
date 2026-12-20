# Jitter reducer - S027 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S027.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.010 ± 0.053 | 154 ± 1 | -2.44 ± 0.01 | -17.5 ± 0.0 | 23.3 ± 3.4 | 40.1 ± 5.4 | 4.9 ± 2.0 | 20.5 ± 1.0 | 2.20 ± 0.50 |
| decision filter only | 0.982 ± 0.064 | 136 ± 6 | -2.62 ± 0.09 | -17.8 ± 0.2 | 21.0 ± 2.4 | 36.1 ± 2.0 | 5.4 ± 2.4 | 15.6 ± 0.5 | 2.20 ± 0.50 |
| command reducer only | 0.978 ± 0.049 | 2 ± 0 | -2.64 ± 0.54 | -10.4 ± 0.2 | 18.1 ± 3.6 | 36.5 ± 6.0 | 8.3 ± 1.5 | 14.9 ± 0.7 | 2.53 ± 0.51 |
| reduced (both stages) | 0.960 ± 0.056 | 1 ± 0 | -2.14 ± 0.09 | -10.1 ± 0.2 | 16.2 ± 3.0 | 33.3 ± 3.1 | 7.3 ± 0.5 | 11.7 ± 0.5 | 2.52 ± 0.50 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S027.png)
