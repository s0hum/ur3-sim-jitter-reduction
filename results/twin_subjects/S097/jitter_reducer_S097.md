# Jitter reducer - S097 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S097.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 2}`
- command reducer: gate 0.1 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.112 ± 0.086 | 229 ± 3 | -2.54 ± 0.03 | -17.8 ± 0.0 | 31.1 ± 7.3 | 61.1 ± 10.4 | 14.1 ± 4.4 | 50.2 ± 0.5 | 0.45 ± 0.05 |
| decision filter only | 1.105 ± 0.075 | 150 ± 0 | -2.51 ± 0.06 | -17.5 ± 0.0 | 33.1 ± 7.7 | 57.9 ± 8.2 | 6.3 ± 0.5 | 22.2 ± 0.7 | 0.27 ± 0.27 |
| command reducer only | 1.022 ± 0.086 | 2 ± 0 | -2.49 ± 0.10 | -11.1 ± 0.2 | 27.4 ± 8.0 | 52.8 ± 11.0 | 19.5 ± 1.0 | 27.8 ± 1.5 | 0.20 ± 0.17 |
| reduced (both stages) | 1.063 ± 0.071 | 2 ± 0 | -2.42 ± 0.10 | -10.3 ± 0.2 | 32.1 ± 7.3 | 54.0 ± 6.8 | 10.7 ± 1.0 | 22.2 ± 0.7 | 0.30 ± 0.30 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S097.png)
