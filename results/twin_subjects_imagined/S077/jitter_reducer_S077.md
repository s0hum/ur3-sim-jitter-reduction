# Jitter reducer - S077 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S077.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.242 ± 0.005 | 228 ± 14 | -2.44 ± 0.02 | -18.0 | 19.1 ± 15.4 | 79.7 ± 16.6 | 1.0 | 41.7 ± 5.6 | 0.63 ± 0.03 |
| decision filter only | 1.226 ± 0.027 | 112 ± 2 | -2.52 ± 0.10 | -17.4 ± 0.1 | 18.6 ± 12.4 | 77.5 ± 10.5 | 2.4 ± 0.5 | 11.0 ± 0.2 | 0.09 ± 0.09 |
| command reducer only | 1.184 ± 0.008 | 4 ± 0 | -2.52 ± 0.03 | -12.9 ± 0.0 | 17.0 ± 13.8 | 71.1 ± 12.6 | 21.5 ± 1.0 | 29.0 ± 2.7 | 0.47 ± 0.47 |
| reduced (both stages) | 1.211 ± 0.025 | 2 ± 0 | -2.49 ± 0.06 | -10.2 ± 0.1 | 18.5 ± 11.7 | 75.1 ± 9.1 | 6.8 ± 1.0 | 11.0 ± 0.2 | 0.19 ± 0.19 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S077.png)
