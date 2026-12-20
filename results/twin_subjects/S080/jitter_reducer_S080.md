# Jitter reducer - S080 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S080.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.032 ± 0.142 | 169 ± 33 | -2.49 ± 0.05 | -17.5 ± 0.0 | 16.2 ± 11.7 | 50.7 ± 32.9 | 2.9 ± 1.0 | 26.3 ± 11.7 | 2.77 ± 0.61 |
| decision filter only | 1.030 ± 0.146 | 145 ± 30 | -2.52 ± 0.02 | -17.6 ± 0.0 | 14.3 ± 12.4 | 48.5 ± 33.3 | 2.4 ± 0.5 | 18.0 ± 9.3 | 2.83 ± 0.47 |
| command reducer only | 0.992 ± 0.118 | 2 ± 0 | -2.16 ± 0.11 | -11.1 ± 0.3 | 13.2 ± 10.4 | 43.6 ± 29.5 | 11.2 ± 0.5 | 16.3 ± 8.0 | 2.16 ± 0.42 |
| reduced (both stages) | 1.003 ± 0.122 | 2 ± 0 | -2.14 ± 0.12 | -10.6 ± 0.9 | 11.3 ± 10.6 | 44.0 ± 29.0 | 10.2 ± 0.5 | 13.9 ± 6.6 | 3.13 ± 0.49 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S080.png)
