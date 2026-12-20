# Jitter reducer - S009 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S009.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0.3 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.019 ± 0.185 | 125 ± 12 | -2.50 ± 0.04 | -17.6 ± 0.0 | 18.8 ± 6.5 | 37.1 ± 17.1 | 2.4 ± 1.5 | 11.0 ± 2.2 | 1.73 ± 0.47 |
| decision filter only | 1.019 ± 0.185 | 125 ± 12 | -2.50 ± 0.04 | -17.6 ± 0.0 | 18.8 ± 6.5 | 37.1 ± 17.1 | 2.4 ± 1.5 | 11.0 ± 2.2 | 1.73 ± 0.47 |
| command reducer only | 1.008 ± 0.176 | 2 ± 0 | -2.13 ± 0.19 | -9.5 ± 0.5 | 15.8 ± 6.9 | 31.0 ± 18.0 | 5.4 ± 1.5 | 6.3 ± 1.5 | 1.79 ± 0.59 |
| reduced (both stages) | 1.008 ± 0.176 | 2 ± 0 | -2.13 ± 0.19 | -9.5 ± 0.5 | 15.8 ± 6.9 | 31.0 ± 18.0 | 5.4 ± 1.5 | 6.3 ± 1.5 | 1.79 ± 0.59 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S009.png)
