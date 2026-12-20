# Jitter reducer - S093 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S093.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.125 ± 0.053 | 128 ± 3 | -2.56 ± 0.08 | -17.6 ± 0.1 | 29.6 ± 28.5 | 60.0 ± 22.5 | 3.9 ± 1.0 | 13.4 ± 0.7 | 1.80 ± 0.20 |
| decision filter only | 1.131 ± 0.042 | 110 ± 10 | -2.61 ± 0.08 | -17.9 ± 0.1 | 28.0 ± 27.8 | 59.9 ± 21.0 | 4.9 | 11.0 ± 1.2 | 2.26 ± 1.70 |
| command reducer only | 1.113 ± 0.041 | 1 ± 0 | -2.51 ± 0.03 | -4.7 ± 1.8 | 26.4 ± 26.2 | 58.0 ± 20.3 | 7.3 ± 1.5 | 11.7 ± 0.5 | 2.53 ± 1.50 |
| reduced (both stages) | 1.122 ± 0.033 | 1 ± 0 | -2.49 ± 0.07 | -3.2 ± 3.4 | 25.9 ± 25.9 | 58.4 ± 19.1 | 6.8 ± 1.0 | 11.0 ± 1.2 | 0.38 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S093.png)
