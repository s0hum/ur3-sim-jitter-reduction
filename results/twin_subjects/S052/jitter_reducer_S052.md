# Jitter reducer - S052 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S052.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.016 ± 0.039 | 174 ± 22 | -2.47 ± 0.03 | -17.5 ± 0.1 | 16.1 ± 5.4 | 52.9 ± 6.0 | 7.8 ± 2.0 | 28.0 ± 7.6 | 1.88 ± 0.42 |
| decision filter only | 0.985 ± 0.027 | 140 ± 21 | -2.60 ± 0.08 | -17.9 ± 0.1 | 16.4 ± 6.4 | 47.3 ± 5.2 | 10.2 ± 5.4 | 19.8 ± 6.6 | 2.12 ± 0.26 |
| command reducer only | 0.962 ± 0.019 | 2 ± 0 | -2.16 ± 0.09 | -10.7 ± 0.7 | 14.4 ± 5.6 | 44.1 ± 6.5 | 11.2 ± 7.3 | 19.5 ± 5.4 | 2.34 ± 0.28 |
| reduced (both stages) | 0.951 ± 0.012 | 1 ± 0 | -2.13 ± 0.06 | -10.6 ± 0.5 | 14.8 ± 6.7 | 41.3 ± 5.7 | 10.2 ± 7.3 | 16.6 ± 4.9 | 2.40 ± 0.22 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S052.png)
