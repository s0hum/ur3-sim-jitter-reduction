# Jitter reducer - S033 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S033.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.909 ± 0.044 | 155 ± 6 | -3.07 ± 0.41 | -18.0 ± 0.1 | 52.7 ± 4.3 | 21.7 ± 2.2 | 10.2 ± 2.4 | 16.3 ± 3.7 | 0.94 ± 0.24 |
| decision filter only | 0.905 ± 0.054 | 123 ± 13 | -2.62 ± 0.11 | -17.8 ± 0.1 | 50.2 ± 4.9 | 20.9 ± 4.4 | 8.8 ± 1.0 | 10.2 ± 3.4 | 1.17 ± 0.03 |
| command reducer only | 0.867 ± 0.055 | 2 ± 0 | -2.52 ± 0.20 | -8.8 ± 0.2 | 48.9 ± 3.4 | 19.6 ± 3.7 | 15.1 ± 3.4 | 11.5 ± 1.7 | 1.03 ± 0.15 |
| reduced (both stages) | 0.884 ± 0.062 | 1 ± 0 | -2.27 ± 0.07 | -7.7 ± 0.2 | 46.7 ± 3.9 | 19.4 ± 6.0 | 10.2 ± 0.5 | 7.8 ± 1.0 | 1.27 ± 0.08 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S033.png)
