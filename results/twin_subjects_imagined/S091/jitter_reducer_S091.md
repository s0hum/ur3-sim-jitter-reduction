# Jitter reducer - S091 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S091.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.232 ± 0.021 | 191 ± 11 | -2.42 ± 0.01 | -17.7 ± 0.3 | 21.4 ± 21.4 | 76.8 ± 22.8 | 2.0 ± 1.0 | 24.1 ± 3.2 | 0.35 |
| decision filter only | 1.203 ± 0.008 | 127 ± 32 | -2.45 ± 0.03 | -17.7 ± 0.3 | 24.6 ± 24.6 | 73.4 ± 26.3 | 0.5 ± 0.5 | 11.5 ± 5.6 | 0.00 |
| command reducer only | 1.157 ± 0.015 | 1 ± 0 | -2.50 ± 0.06 | -10.4 ± 1.3 | 17.3 ± 17.3 | 64.9 ± 19.7 | 14.6 ± 2.9 | 11.7 ± 4.4 | 0.00 |
| reduced (both stages) | 1.169 ± 0.021 | 1 ± 0 | -2.52 ± 0.10 | 1.1 ± 9.8 | 21.3 ± 21.3 | 69.2 ± 26.0 | 11.2 ± 5.4 | 10.0 ± 4.1 | 0.18 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S091.png)
