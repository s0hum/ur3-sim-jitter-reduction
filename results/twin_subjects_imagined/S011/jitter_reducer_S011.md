# Jitter reducer - S011 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S011.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.159 ± 0.062 | 122 ± 81 | -2.49 ± 0.06 | -18.2 | 27.1 ± 26.5 | 69.3 ± 30.1 | 2.9 ± 2.0 | 15.9 ± 13.9 | 0.00 |
| decision filter only | 1.161 ± 0.048 | 41 ± 27 | -2.43 ± 0.00 | -17.3 ± 0.0 | 21.9 ± 21.9 | 68.7 ± 29.9 | 0.5 ± 0.5 | 2.0 ± 2.0 | 0.00 |
| command reducer only | 1.133 ± 0.082 | 2 ± 2 | -2.43 ± 0.01 | 15.5 ± 23.6 | 25.2 ± 24.2 | 68.0 ± 31.0 | 12.2 ± 11.2 | 11.7 ± 9.8 | 0.12 ± 0.12 |
| reduced (both stages) | 1.155 ± 0.052 | 1 ± 0 | -2.77 ± 0.36 | 21.6 ± 0.8 | 21.6 ± 21.6 | 67.9 ± 30.3 | 1.5 ± 1.5 | 2.0 ± 2.0 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S011.png)
