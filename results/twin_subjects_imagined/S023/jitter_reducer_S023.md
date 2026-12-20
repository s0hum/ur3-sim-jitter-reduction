# Jitter reducer - S023 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S023.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.816 ± 0.036 | 121 ± 4 | -3.56 ± 0.27 | -18.1 ± 0.1 | 16.4 ± 3.1 | 20.6 ± 3.5 | 8.3 ± 0.5 | 13.4 ± 1.2 | 1.31 ± 0.25 |
| decision filter only | 0.781 ± 0.031 | 84 ± 3 | -2.99 ± 0.39 | -18.0 ± 0.1 | 13.5 ± 1.6 | 16.3 ± 2.7 | 4.4 ± 1.5 | 6.1 ± 0.2 | 1.78 ± 0.48 |
| command reducer only | 0.776 ± 0.034 | 1 ± 0 | -1.98 ± 0.02 | -9.4 ± 0.1 | 13.4 ± 3.1 | 18.4 ± 2.6 | 4.9 ± 2.0 | 9.0 ± 0.2 | 1.68 ± 0.28 |
| reduced (both stages) | 0.763 ± 0.029 | 1 ± 0 | -1.84 ± 0.07 | -8.7 ± 0.0 | 11.8 ± 0.8 | 15.4 ± 3.1 | 3.4 ± 1.5 | 5.9 | 2.11 ± 0.60 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S023.png)
