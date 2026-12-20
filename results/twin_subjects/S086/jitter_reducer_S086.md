# Jitter reducer - S086 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S086.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.999 ± 0.091 | 177 ± 3 | -2.53 ± 0.10 | -17.5 ± 0.0 | 22.6 ± 15.4 | 47.1 ± 18.2 | 6.1 ± 2.4 | 27.4 ± 1.0 | 1.56 ± 0.02 |
| decision filter only | 0.999 ± 0.091 | 177 ± 3 | -2.53 ± 0.10 | -17.5 ± 0.0 | 22.6 ± 15.4 | 47.1 ± 18.2 | 6.1 ± 2.4 | 27.4 ± 1.0 | 1.56 ± 0.02 |
| command reducer only | 0.943 ± 0.086 | 2 ± 0 | -2.21 ± 0.04 | -11.2 ± 0.0 | 18.8 ± 13.3 | 37.1 ± 17.1 | 9.0 ± 1.4 | 19.2 ± 0.5 | 1.97 ± 0.07 |
| reduced (both stages) | 0.943 ± 0.086 | 2 ± 0 | -2.21 ± 0.04 | -11.2 ± 0.0 | 18.8 ± 13.3 | 37.1 ± 17.1 | 9.0 ± 1.4 | 19.2 ± 0.5 | 1.97 ± 0.07 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S086.png)
