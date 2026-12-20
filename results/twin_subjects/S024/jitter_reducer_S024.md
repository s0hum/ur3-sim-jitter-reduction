# Jitter reducer - S024 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S024.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.869 ± 0.079 | 166 ± 2 | -2.46 ± 0.03 | -17.6 ± 0.1 | 58.1 ± 0.9 | 22.7 ± 6.9 | 5.9 ± 1.0 | 20.2 ± 0.2 | 1.60 ± 0.10 |
| decision filter only | 0.865 ± 0.105 | 130 ± 8 | -2.46 ± 0.02 | -17.6 ± 0.0 | 56.8 ± 0.7 | 20.5 ± 8.6 | 5.4 ± 0.5 | 12.0 ± 0.7 | 1.73 ± 0.03 |
| command reducer only | 0.849 ± 0.088 | 3 ± 0 | -2.34 ± 0.04 | -11.4 ± 1.0 | 52.0 ± 0.1 | 20.4 ± 7.7 | 11.7 ± 1.0 | 16.3 ± 0.7 | 1.88 ± 0.04 |
| reduced (both stages) | 0.860 ± 0.110 | 2 ± 0 | -2.35 ± 0.07 | -10.5 ± 0.9 | 52.3 ± 1.6 | 19.9 ± 9.5 | 9.3 ± 1.5 | 12.0 ± 0.7 | 1.93 ± 0.01 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S024.png)
