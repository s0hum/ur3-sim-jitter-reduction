# Jitter reducer - S057 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S057.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 4}`
- command reducer: gate 0 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.164 ± 0.041 | 210 ± 16 | -2.43 ± 0.00 | -18.0 | 18.0 ± 15.2 | 81.6 ± 15.6 | 2.4 ± 1.4 | 37.7 ± 9.4 | 1.70 ± 0.20 |
| decision filter only | 1.190 ± 0.014 | 127 ± 1 | -2.42 ± 0.00 | -17.3 | 12.6 ± 12.6 | 84.9 ± 13.4 | 0.0 | 12.5 ± 1.9 | 0.00 |
| command reducer only | 1.043 ± 0.042 | 1 ± 0 | -2.41 ± 0.07 | -9.4 ± 0.3 | 11.9 ± 11.9 | 64.1 ± 9.3 | 11.8 ± 2.4 | 15.4 ± 4.8 | 2.26 |
| reduced (both stages) | 1.130 ± 0.007 | 0 ± 0 | -2.31 ± 0.03 | -3.8 ± 4.0 | 10.0 ± 10.0 | 76.2 ± 8.7 | 9.0 ± 2.4 | 11.0 ± 3.4 | 0.46 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S057.png)
