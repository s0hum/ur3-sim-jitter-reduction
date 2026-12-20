# Jitter reducer - S099 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S099.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 2}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.122 ± 0.011 | 177 ± 5 | -3.00 ± 0.18 | -18.1 ± 0.1 | 34.4 ± 7.9 | 44.6 ± 5.5 | 12.7 ± 2.9 | 21.7 ± 3.7 | 0.58 ± 0.12 |
| decision filter only | 1.113 ± 0.004 | 111 ± 15 | -2.56 ± 0.02 | -17.7 ± 0.1 | 30.1 ± 8.2 | 39.8 ± 2.7 | 5.4 ± 1.5 | 9.8 ± 1.0 | 0.44 ± 0.36 |
| command reducer only | 1.079 ± 0.002 | 2 ± 0 | -2.56 ± 0.09 | -7.5 ± 2.6 | 30.7 ± 6.3 | 40.8 ± 3.3 | 16.1 ± 1.5 | 13.2 | 1.00 ± 0.05 |
| reduced (both stages) | 1.095 ± 0.002 | 1 ± 0 | -2.76 ± 0.57 | -1.4 ± 4.4 | 27.9 ± 7.0 | 37.7 ± 2.7 | 11.2 ± 1.5 | 9.8 ± 1.0 | 0.34 ± 0.10 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S099.png)
