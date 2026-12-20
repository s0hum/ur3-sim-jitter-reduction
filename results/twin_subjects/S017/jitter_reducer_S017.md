# Jitter reducer - S017 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S017.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.972 ± 0.057 | 159 ± 5 | -2.44 ± 0.02 | -17.4 ± 0.1 | 27.3 ± 9.3 | 34.5 ± 10.7 | 2.4 ± 1.5 | 26.8 ± 1.0 | 2.16 ± 0.11 |
| decision filter only | 0.965 ± 0.063 | 155 ± 1 | -2.44 ± 0.02 | -17.4 ± 0.2 | 27.2 ± 9.5 | 34.2 ± 10.9 | 4.4 ± 3.4 | 24.4 ± 1.5 | 2.16 ± 0.11 |
| command reducer only | 0.932 ± 0.052 | 2 ± 0 | -2.07 ± 0.02 | -9.9 ± 0.6 | 23.3 ± 6.2 | 27.0 ± 9.3 | 4.4 ± 1.5 | 14.4 ± 0.2 | 2.57 ± 0.09 |
| reduced (both stages) | 0.928 ± 0.055 | 2 ± 0 | -2.08 ± 0.03 | -9.9 ± 0.7 | 23.1 ± 6.4 | 27.0 ± 9.3 | 4.9 ± 2.0 | 14.4 ± 0.2 | 2.57 ± 0.09 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S017.png)
