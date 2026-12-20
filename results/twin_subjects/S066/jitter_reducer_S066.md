# Jitter reducer - S066 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S066.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.019 ± 0.026 | 185 ± 14 | -2.53 ± 0.04 | -17.9 ± 0.1 | 42.7 ± 10.7 | 48.8 ± 10.9 | 6.1 ± 0.5 | 34.6 ± 4.8 | 1.26 ± 0.43 |
| decision filter only | 1.005 ± 0.034 | 147 ± 10 | -2.52 ± 0.00 | -17.8 ± 0.1 | 41.1 ± 12.1 | 47.2 ± 14.2 | 4.3 ± 0.5 | 22.8 ± 3.1 | 1.79 ± 0.39 |
| command reducer only | 0.955 ± 0.016 | 2 ± 0 | -2.46 ± 0.01 | -11.1 ± 0.0 | 40.2 ± 9.6 | 44.9 ± 10.3 | 12.8 ± 3.3 | 27.8 ± 2.4 | 1.58 ± 0.42 |
| reduced (both stages) | 0.981 ± 0.031 | 2 ± 0 | -2.49 ± 0.12 | -10.3 ± 0.2 | 37.5 ± 12.1 | 47.0 ± 14.2 | 9.9 ± 1.4 | 20.6 ± 1.9 | 1.86 ± 0.14 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S066.png)
