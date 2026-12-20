# Jitter reducer - S041 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S041.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.219 ± 0.008 | 152 ± 10 | -2.43 ± 0.01 | -17.7 ± 0.3 | 24.9 ± 22.5 | 74.9 ± 22.3 | 1.4 ± 0.5 | 15.7 ± 2.7 | 0.98 ± 0.28 |
| decision filter only | 1.242 ± 0.034 | 105 ± 2 | -2.48 ± 0.06 | -17.9 ± 0.6 | 20.8 ± 20.0 | 77.4 ± 18.2 | 1.0 ± 1.0 | 7.5 ± 0.2 | 2.01 ± 0.25 |
| command reducer only | 1.198 ± 0.024 | 2 ± 0 | -2.46 ± 0.01 | -3.4 ± 1.6 | 21.5 ± 19.3 | 72.0 ± 19.0 | 14.4 | 11.1 ± 1.0 | 1.67 ± 0.06 |
| reduced (both stages) | 1.237 ± 0.046 | 1 ± 0 | -2.47 ± 0.03 | 8.1 ± 6.9 | 18.6 ± 17.7 | 76.6 ± 15.7 | 6.2 ± 1.4 | 6.8 | 2.26 ± 0.32 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S041.png)
