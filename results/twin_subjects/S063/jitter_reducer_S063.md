# Jitter reducer - S063 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S063.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.104 ± 0.065 | 205 ± 20 | -2.46 ± 0.03 | -17.6 ± 0.2 | 25.5 ± 18.8 | 63.1 ± 20.1 | 5.9 ± 1.0 | 35.4 ± 7.1 | 1.79 ± 1.04 |
| decision filter only | 1.097 ± 0.083 | 127 ± 20 | -2.50 ± 0.08 | -17.4 ± 0.1 | 22.6 ± 18.2 | 56.4 ± 23.2 | 1.5 ± 0.5 | 14.1 ± 4.9 | 1.46 ± 0.49 |
| command reducer only | 1.030 ± 0.056 | 2 ± 0 | -2.38 ± 0.19 | -10.5 ± 0.9 | 22.8 ± 17.4 | 52.7 ± 16.7 | 17.1 ± 3.4 | 18.8 ± 4.1 | 1.77 ± 0.97 |
| reduced (both stages) | 1.072 ± 0.075 | 1 ± 0 | -2.29 ± 0.13 | -8.9 ± 0.8 | 20.7 ± 16.8 | 51.2 ± 21.7 | 4.9 ± 2.0 | 14.1 ± 4.9 | 1.77 ± 0.49 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S063.png)
