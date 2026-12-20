# Jitter reducer - S096 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S096.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.037 ± 0.049 | 194 ± 10 | -2.55 ± 0.05 | -18.1 ± 0.1 | 33.5 ± 27.4 | 52.6 ± 25.9 | 10.9 ± 1.4 | 27.6 ± 0.2 | 0.38 ± 0.38 |
| decision filter only | 0.985 ± 0.104 | 139 ± 7 | -2.44 ± 0.00 | -17.5 ± 0.0 | 40.3 ± 35.3 | 47.3 ± 29.3 | 3.3 ± 0.5 | 14.2 ± 2.2 | 0.43 ± 0.33 |
| command reducer only | 0.965 ± 0.064 | 2 ± 0 | -2.45 ± 0.13 | -11.1 ± 0.0 | 30.2 ± 24.8 | 45.4 ± 24.6 | 19.4 ± 1.4 | 18.7 ± 0.5 | 0.16 ± 0.16 |
| reduced (both stages) | 0.954 ± 0.097 | 1 ± 0 | -2.29 ± 0.06 | -10.3 ± 0.6 | 38.6 ± 33.5 | 43.1 ± 25.9 | 11.3 ± 0.9 | 13.7 ± 1.7 | 0.48 ± 0.06 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S096.png)
