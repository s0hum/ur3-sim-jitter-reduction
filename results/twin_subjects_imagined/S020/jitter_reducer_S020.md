# Jitter reducer - S020 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S020.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.119 ± 0.038 | 200 ± 11 | -2.47 ± 0.02 | -17.7 ± 0.0 | 29.8 ± 29.8 | 64.4 ± 26.9 | 5.4 ± 0.5 | 26.1 ± 2.7 | 0.00 |
| decision filter only | 1.084 ± 0.065 | 106 ± 4 | -2.46 ± 0.00 | -17.4 ± 0.1 | 31.2 ± 31.2 | 53.3 ± 24.9 | 0.5 ± 0.5 | 7.6 ± 1.2 | 0.00 |
| command reducer only | 0.998 ± 0.050 | 0 ± 0 | -2.33 ± 0.00 | -8.7 ± 0.4 | 27.6 ± 27.6 | 44.3 ± 20.0 | 12.2 ± 2.4 | 10.0 ± 0.2 | 0.00 |
| reduced (both stages) | 1.042 ± 0.062 | 0 ± 0 | -2.53 ± 0.28 | -5.3 ± 2.5 | 26.7 ± 26.7 | 46.2 ± 23.0 | 8.8 ± 1.0 | 7.3 ± 1.5 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S020.png)
