# Jitter reducer - S052 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S052.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.097 ± 0.025 | 182 ± 19 | -2.44 ± 0.01 | -18.0 | 35.3 ± 13.0 | 62.2 ± 14.7 | 4.9 ± 1.0 | 34.6 ± 6.3 | 1.35 ± 0.20 |
| decision filter only | 1.018 ± 0.072 | 134 ± 1 | -2.66 ± 0.09 | -18.0 ± 0.1 | 32.4 ± 12.8 | 52.0 ± 21.3 | 15.6 ± 4.9 | 19.0 ± 1.0 | 0.77 ± 0.37 |
| command reducer only | 1.041 ± 0.046 | 2 ± 0 | -2.42 ± 0.04 | -10.7 ± 0.4 | 33.1 ± 12.0 | 58.3 ± 15.9 | 11.7 ± 1.0 | 27.3 ± 3.4 | 0.78 ± 0.35 |
| reduced (both stages) | 0.994 ± 0.072 | 1 ± 0 | -2.35 ± 0.04 | -10.2 ± 0.3 | 31.0 ± 12.5 | 51.6 ± 19.9 | 14.6 ± 2.0 | 17.3 ± 0.2 | 1.08 ± 0.37 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S052.png)
