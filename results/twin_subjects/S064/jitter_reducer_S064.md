# Jitter reducer - S064 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S064.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.958 ± 0.012 | 173 ± 12 | -2.53 ± 0.04 | -17.7 ± 0.1 | 39.6 ± 15.7 | 40.4 ± 14.5 | 9.3 ± 3.4 | 25.9 ± 5.4 | 1.25 ± 0.82 |
| decision filter only | 0.934 ± 0.006 | 135 | -3.02 ± 0.47 | -18.0 ± 0.1 | 35.6 ± 18.6 | 32.7 ± 9.6 | 9.3 ± 1.5 | 15.9 ± 1.7 | 1.38 ± 1.22 |
| command reducer only | 0.910 ± 0.006 | 2 ± 0 | -2.29 ± 0.03 | -10.4 ± 0.4 | 36.0 ± 16.5 | 35.9 ± 14.4 | 11.2 ± 0.5 | 17.8 ± 3.2 | 1.32 ± 1.10 |
| reduced (both stages) | 0.912 ± 0.006 | 1 ± 0 | -2.47 ± 0.10 | -9.7 ± 0.3 | 32.4 ± 18.8 | 29.9 ± 9.2 | 11.7 ± 3.9 | 14.1 ± 0.5 | 1.70 ± 1.22 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S064.png)
