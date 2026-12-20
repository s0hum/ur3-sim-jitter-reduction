# Jitter reducer - S017 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S017.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.029 ± 0.012 | 191 ± 7 | -2.44 ± 0.02 | -17.6 ± 0.1 | 18.4 ± 0.2 | 46.1 ± 0.6 | 5.9 ± 1.0 | 34.9 ± 0.7 | 2.08 ± 0.20 |
| decision filter only | 1.018 ± 0.007 | 141 ± 3 | -2.51 ± 0.06 | -17.5 ± 0.1 | 16.7 ± 1.1 | 39.8 ± 3.0 | 2.9 | 18.3 ± 0.2 | 2.28 ± 0.28 |
| command reducer only | 0.961 ± 0.004 | 2 ± 0 | -2.19 ± 0.04 | -11.2 ± 0.7 | 14.6 ± 1.3 | 36.8 ± 1.6 | 9.8 ± 3.9 | 18.8 ± 1.7 | 2.50 ± 0.30 |
| reduced (both stages) | 0.981 ± 0.007 | 2 ± 0 | -2.26 ± 0.02 | -10.6 ± 0.5 | 14.6 ± 0.4 | 34.0 ± 3.0 | 8.8 ± 1.0 | 18.3 ± 0.2 | 2.55 ± 0.33 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S017.png)
