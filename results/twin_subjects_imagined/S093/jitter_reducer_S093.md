# Jitter reducer - S093 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S093.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.057 ± 0.096 | 156 ± 12 | -2.45 ± 0.02 | -18.4 | 44.8 ± 30.1 | 54.2 ± 29.2 | 2.4 ± 1.5 | 21.2 ± 6.1 | 0.69 ± 0.69 |
| decision filter only | 1.060 ± 0.084 | 135 ± 3 | -2.46 ± 0.03 | -17.8 ± 0.3 | 42.9 ± 29.9 | 54.3 ± 28.0 | 3.9 ± 2.0 | 15.4 ± 1.2 | 0.98 ± 0.72 |
| command reducer only | 1.019 ± 0.075 | 1 ± 0 | -2.38 ± 0.01 | -5.8 ± 2.4 | 41.0 ± 27.1 | 51.9 ± 26.0 | 11.2 ± 0.5 | 14.9 ± 4.1 | 1.17 ± 0.83 |
| reduced (both stages) | 1.034 ± 0.072 | 1 ± 0 | -2.36 ± 0.02 | -5.3 ± 2.1 | 39.1 ± 27.1 | 53.9 ± 26.8 | 12.2 ± 0.5 | 14.1 ± 2.4 | 1.29 ± 0.88 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S093.png)
