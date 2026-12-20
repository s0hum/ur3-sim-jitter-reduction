# Jitter reducer - S003 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S003.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.189 ± 0.023 | 236 ± 18 | -2.42 | nan | 26.9 ± 26.9 | 73.1 ± 26.9 | 1.9 | 38.6 ± 5.0 | 0.00 |
| decision filter only | 1.179 ± 0.022 | 121 ± 4 | -2.42 | -17.3 | 27.7 ± 27.7 | 71.8 ± 27.7 | 0.5 ± 0.5 | 9.8 ± 0.7 | 0.00 |
| command reducer only | 1.149 ± 0.026 | 3 ± 0 | -2.58 ± 0.01 | -12.5 ± 0.5 | 25.4 ± 25.4 | 67.4 ± 25.5 | 22.7 ± 3.8 | 22.3 ± 0.7 | 0.00 |
| reduced (both stages) | 1.154 ± 0.031 | 2 ± 0 | -2.48 ± 0.01 | -4.2 ± 3.2 | 27.8 ± 27.8 | 67.7 ± 27.6 | 9.9 ± 1.4 | 9.8 ± 0.7 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S003.png)
