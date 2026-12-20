# Jitter reducer - S104 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S104.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.934 ± 0.055 | 164 ± 18 | -2.46 ± 0.01 | -17.7 ± 0.1 | 27.7 ± 14.7 | 50.7 ± 14.2 | 9.3 ± 0.5 | 28.0 ± 6.1 | 1.02 ± 0.39 |
| decision filter only | 0.928 ± 0.044 | 142 ± 15 | -2.45 ± 0.00 | -17.7 ± 0.1 | 27.1 ± 14.0 | 48.9 ± 13.7 | 7.8 | 20.5 ± 4.9 | 1.09 ± 0.47 |
| command reducer only | 0.895 ± 0.055 | 2 ± 0 | -2.15 ± 0.09 | -9.9 ± 0.7 | 25.7 ± 12.1 | 46.0 ± 15.2 | 7.3 ± 0.5 | 16.6 ± 4.9 | 1.46 ± 0.33 |
| reduced (both stages) | 0.900 ± 0.042 | 2 ± 0 | -2.14 ± 0.06 | -9.5 ± 0.5 | 24.5 ± 11.8 | 45.2 ± 13.9 | 6.3 ± 0.5 | 15.4 ± 4.6 | 1.48 ± 0.40 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S104.png)
