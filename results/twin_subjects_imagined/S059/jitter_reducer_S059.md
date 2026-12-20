# Jitter reducer - S059 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S059.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.109 ± 0.014 | 183 ± 4 | -2.89 ± 0.11 | -18.0 ± 0.2 | 19.5 ± 17.7 | 51.3 ± 14.2 | 9.3 ± 0.5 | 22.9 ± 1.5 | 0.37 ± 0.29 |
| decision filter only | 1.100 ± 0.031 | 141 ± 6 | -2.72 ± 0.08 | -17.8 ± 0.3 | 19.5 ± 17.9 | 50.0 ± 10.5 | 6.3 ± 1.5 | 12.9 ± 0.2 | 0.61 ± 0.61 |
| command reducer only | 1.044 ± 0.011 | 2 ± 0 | -2.64 ± 0.08 | -11.6 ± 0.3 | 18.7 ± 16.7 | 42.7 ± 10.9 | 17.6 ± 3.9 | 16.6 ± 1.0 | 0.73 ± 0.55 |
| reduced (both stages) | 1.061 ± 0.030 | 2 ± 0 | -2.47 ± 0.04 | -9.6 ± 0.0 | 18.9 ± 16.7 | 44.7 ± 8.2 | 14.1 ± 2.4 | 11.0 ± 0.2 | 0.77 ± 0.77 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S059.png)
