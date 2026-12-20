# Jitter reducer - S046 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S046.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.108 ± 0.055 | 205 ± 8 | -2.65 ± 0.10 | -18.1 ± 0.1 | 25.6 ± 21.3 | 60.1 ± 26.5 | 9.9 ± 5.2 | 28.6 ± 1.2 | 0.35 ± 0.18 |
| decision filter only | 1.128 ± 0.052 | 129 ± 13 | -2.53 ± 0.08 | -17.9 ± 0.0 | 25.3 ± 21.6 | 62.9 ± 28.3 | 3.3 ± 1.4 | 11.3 ± 2.2 | 0.43 ± 0.17 |
| command reducer only | 1.042 ± 0.045 | 2 ± 0 | -2.58 ± 0.15 | -11.5 ± 0.8 | 23.4 ± 18.9 | 53.9 ± 22.7 | 24.1 ± 1.4 | 17.3 ± 1.9 | 0.24 ± 0.20 |
| reduced (both stages) | 1.113 ± 0.034 | 1 ± 0 | -2.51 ± 0.06 | -5.1 ± 3.8 | 23.1 ± 19.5 | 60.3 ± 24.3 | 10.4 ± 0.9 | 9.8 ± 1.7 | 0.69 ± 0.24 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S046.png)
