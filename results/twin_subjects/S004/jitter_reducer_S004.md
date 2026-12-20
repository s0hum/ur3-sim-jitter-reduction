# Jitter reducer - S004 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S004.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.844 ± 0.101 | 140 ± 3 | -2.49 ± 0.08 | -17.4 ± 0.0 | 38.0 ± 17.2 | 30.7 ± 15.6 | 2.4 ± 2.4 | 17.8 ± 1.2 | 1.48 ± 0.28 |
| decision filter only | 0.844 ± 0.101 | 140 ± 3 | -2.49 ± 0.08 | -17.4 ± 0.0 | 38.0 ± 17.2 | 30.7 ± 15.6 | 2.4 ± 2.4 | 17.8 ± 1.2 | 1.48 ± 0.28 |
| command reducer only | 0.826 ± 0.090 | 1 ± 0 | -2.04 ± 0.03 | -10.1 ± 0.0 | 31.2 ± 15.3 | 26.2 ± 14.7 | 4.4 ± 0.5 | 11.7 ± 1.5 | 1.86 ± 0.34 |
| reduced (both stages) | 0.826 ± 0.090 | 1 ± 0 | -2.04 ± 0.03 | -10.1 ± 0.0 | 31.2 ± 15.3 | 26.2 ± 14.7 | 4.4 ± 0.5 | 11.7 ± 1.5 | 1.86 ± 0.34 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S004.png)
