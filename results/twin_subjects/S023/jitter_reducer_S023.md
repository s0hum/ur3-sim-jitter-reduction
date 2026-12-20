# Jitter reducer - S023 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S023.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.878 ± 0.020 | 153 ± 7 | -2.50 ± 0.09 | -17.8 ± 0.2 | 17.7 ± 3.2 | 33.2 ± 7.7 | 3.4 ± 1.5 | 22.0 ± 2.0 | 2.58 ± 0.12 |
| decision filter only | 0.871 ± 0.020 | 121 ± 5 | -2.54 ± 0.09 | -17.7 ± 0.2 | 15.2 ± 2.4 | 27.1 ± 7.7 | 1.5 ± 0.5 | 12.9 ± 2.2 | 2.75 ± 0.16 |
| command reducer only | 0.838 ± 0.009 | 2 ± 0 | -2.04 ± 0.08 | -10.0 ± 0.3 | 14.0 ± 2.6 | 26.1 ± 5.7 | 8.3 ± 0.5 | 13.2 ± 2.0 | 2.50 ± 0.47 |
| reduced (both stages) | 0.853 ± 0.013 | 1 ± 0 | -1.91 ± 0.04 | -9.5 ± 0.4 | 12.2 ± 1.6 | 22.4 ± 6.5 | 4.9 | 10.7 ± 1.0 | 3.08 ± 0.15 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S023.png)
