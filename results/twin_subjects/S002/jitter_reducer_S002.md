# Jitter reducer - S002 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S002.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.932 ± 0.085 | 153 ± 10 | -2.50 ± 0.05 | -17.6 ± 0.2 | 32.2 ± 8.6 | 33.4 ± 10.0 | 4.9 ± 1.0 | 23.7 ± 4.1 | 2.07 ± 0.29 |
| decision filter only | 0.938 ± 0.080 | 145 ± 9 | -2.49 ± 0.08 | -17.5 ± 0.1 | 31.0 ± 8.1 | 33.6 ± 9.8 | 3.9 ± 1.0 | 21.0 ± 4.4 | 2.01 ± 0.35 |
| command reducer only | 0.902 ± 0.079 | 2 ± 0 | -2.19 ± 0.03 | -10.0 ± 0.3 | 27.4 ± 8.3 | 29.1 ± 12.1 | 7.8 ± 2.0 | 17.6 ± 2.9 | 2.33 ± 0.41 |
| reduced (both stages) | 0.911 ± 0.075 | 2 ± 0 | -2.17 ± 0.05 | -9.8 ± 0.4 | 26.4 ± 8.1 | 29.6 ± 10.9 | 5.9 ± 1.0 | 16.6 ± 2.4 | 2.38 ± 0.40 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S002.png)
