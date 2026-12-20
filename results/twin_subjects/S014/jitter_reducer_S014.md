# Jitter reducer - S014 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S014.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.907 ± 0.122 | 137 ± 23 | -2.44 ± 0.02 | -17.3 ± 0.0 | 36.7 ± 23.4 | 37.5 ± 19.7 | 2.9 ± 2.0 | 18.0 ± 6.8 | 1.66 ± 0.20 |
| decision filter only | 0.890 ± 0.100 | 122 ± 16 | -2.45 ± 0.03 | -17.4 ± 0.1 | 36.5 ± 22.0 | 34.4 ± 16.3 | 2.4 ± 1.5 | 13.2 ± 2.9 | 1.78 ± 0.08 |
| command reducer only | 0.895 ± 0.098 | 3 ± 0 | -2.25 ± 0.02 | -10.5 ± 0.2 | 32.7 ± 21.5 | 35.1 ± 17.4 | 4.9 ± 2.0 | 16.6 ± 5.9 | 1.74 ± 0.06 |
| reduced (both stages) | 0.884 ± 0.080 | 2 ± 0 | -2.25 ± 0.02 | -10.3 ± 0.3 | 32.5 ± 20.2 | 32.0 ± 14.1 | 3.9 ± 1.0 | 12.2 ± 2.0 | 1.89 ± 0.03 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S014.png)
