# Jitter reducer - S006 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S006.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.153 ± 0.062 | 210 ± 18 | -2.50 ± 0.08 | -18.4 | 28.3 ± 28.3 | 67.5 ± 32.5 | 2.9 ± 2.0 | 29.3 ± 5.4 | 0.00 |
| decision filter only | 1.167 ± 0.040 | 105 ± 10 | -2.46 ± 0.04 | -17.5 ± 0.2 | 25.3 ± 25.3 | 69.0 ± 29.1 | 1.0 ± 1.0 | 7.3 ± 1.5 | 0.00 |
| command reducer only | 1.056 ± 0.057 | 0 ± 0 | -2.33 ± 0.06 | -6.5 ± 2.0 | 25.5 ± 25.5 | 55.8 ± 26.0 | 11.7 | 8.8 | 0.48 |
| reduced (both stages) | 1.135 ± 0.019 | 0 ± 0 | -2.36 ± 0.06 | -3.3 ± 3.3 | 21.7 ± 21.7 | 62.2 ± 22.8 | 5.4 ± 0.5 | 7.3 ± 1.5 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S006.png)
