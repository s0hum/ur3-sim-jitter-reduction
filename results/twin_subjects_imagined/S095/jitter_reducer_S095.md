# Jitter reducer - S095 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S095.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.049 ± 0.066 | 157 ± 5 | -2.50 ± 0.07 | -18.1 | 56.8 ± 10.7 | 40.0 ± 7.6 | 2.8 ± 1.9 | 21.4 ± 0.2 | 0.58 ± 0.58 |
| decision filter only | 1.034 ± 0.071 | 120 ± 8 | -2.52 ± 0.08 | -17.9 ± 0.1 | 53.3 ± 14.8 | 37.7 ± 7.1 | 3.8 ± 1.9 | 13.0 ± 1.9 | 1.04 ± 1.01 |
| command reducer only | 0.986 ± 0.096 | 0 ± 0 | -2.44 ± 0.10 | -4.8 ± 2.6 | 48.1 ± 13.7 | 39.6 ± 9.3 | 9.9 ± 0.5 | 13.2 ± 1.7 | 1.33 ± 1.04 |
| reduced (both stages) | 1.012 ± 0.082 | 0 ± 0 | -2.38 ± 0.12 | -2.9 ± 2.1 | 44.9 ± 14.9 | 37.7 ± 8.7 | 8.0 ± 1.4 | 11.0 ± 1.4 | 1.42 ± 1.14 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S095.png)
