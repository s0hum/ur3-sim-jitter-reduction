# Jitter reducer - S001 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S001.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.979 ± 0.142 | 137 ± 1 | -3.12 ± 0.45 | -18.2 ± 0.0 | 16.0 ± 15.6 | 51.8 ± 33.0 | 15.6 ± 0.5 | 14.9 ± 0.5 | 1.49 ± 0.39 |
| decision filter only | 0.957 ± 0.127 | 106 ± 2 | -3.07 ± 0.45 | -18.1 ± 0.1 | 12.5 ± 12.5 | 46.1 ± 33.2 | 13.2 | 8.9 ± 0.2 | 1.86 |
| command reducer only | 0.948 ± 0.139 | 1 ± 0 | -2.41 ± 0.08 | -9.8 ± 0.4 | 14.3 ± 14.3 | 49.5 ± 32.8 | 13.2 ± 0.9 | 11.8 ± 0.7 | 2.15 |
| reduced (both stages) | 0.942 ± 0.122 | 1 ± 0 | -2.45 ± 0.14 | -7.3 ± 2.1 | 11.4 ± 11.4 | 44.2 ± 32.7 | 10.9 ± 1.4 | 6.7 ± 1.9 | 1.01 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S001.png)
