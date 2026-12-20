# Jitter reducer - S015 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S015.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.015 ± 0.186 | 154 ± 15 | -2.43 ± 0.01 | -17.4 ± 0.1 | 35.2 ± 35.2 | 56.1 ± 43.2 | 3.9 ± 1.0 | 16.1 ± 3.4 | 0.56 |
| decision filter only | 1.021 ± 0.179 | 123 ± 23 | -2.48 ± 0.05 | -17.6 ± 0.3 | 33.3 ± 33.3 | 55.0 ± 43.4 | 3.4 ± 0.5 | 10.7 ± 3.4 | 1.30 |
| command reducer only | 0.983 ± 0.173 | 2 ± 0 | -2.42 ± 0.06 | -9.3 ± 3.2 | 32.3 ± 32.3 | 49.6 ± 39.4 | 11.7 ± 2.9 | 11.5 ± 3.7 | 1.04 |
| reduced (both stages) | 1.006 ± 0.160 | 1 ± 0 | -2.43 ± 0.04 | -7.7 ± 3.7 | 31.2 ± 31.2 | 51.1 ± 39.5 | 10.7 ± 2.9 | 10.7 ± 3.4 | 1.64 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S015.png)
