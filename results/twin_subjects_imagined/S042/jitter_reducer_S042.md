# Jitter reducer - S042 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S042.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.959 ± 0.035 | 163 ± 8 | -2.43 ± 0.01 | -17.6 ± 0.1 | 61.2 ± 9.6 | 34.3 ± 9.6 | 4.9 ± 2.0 | 27.6 ± 0.7 | 1.14 ± 0.54 |
| decision filter only | 0.903 ± 0.034 | 134 ± 5 | -2.65 ± 0.11 | -18.2 ± 0.1 | 57.3 ± 8.5 | 25.6 ± 7.7 | 12.7 ± 3.9 | 19.5 ± 0.5 | 1.33 ± 0.48 |
| command reducer only | 0.942 ± 0.041 | 2 ± 0 | -2.32 ± 0.03 | -9.7 ± 0.1 | 55.7 ± 10.6 | 36.3 ± 10.4 | 8.3 ± 5.4 | 22.0 ± 1.0 | 1.50 ± 0.52 |
| reduced (both stages) | 0.903 ± 0.036 | 1 ± 0 | -2.35 ± 0.01 | -9.6 ± 0.0 | 52.6 ± 10.5 | 28.7 ± 7.8 | 11.7 ± 4.9 | 17.6 ± 0.5 | 1.58 ± 0.40 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S042.png)
