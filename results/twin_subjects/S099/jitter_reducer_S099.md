# Jitter reducer - S099 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S099.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.186 ± 0.001 | 34 ± 11 | -2.46 ± 0.02 | -17.9 ± 0.1 | 26.5 ± 26.5 | 70.7 ± 24.0 | 2.0 ± 1.0 | 0.0 | 0.00 |
| decision filter only | 1.186 ± 0.002 | 27 ± 14 | -2.43 ± 0.00 | -17.5 | 26.7 ± 26.7 | 70.2 ± 23.5 | 0.5 ± 0.5 | 0.0 | 0.00 |
| command reducer only | 1.183 ± 0.002 | 0 ± 0 | -2.40 ± 0.03 | 31.3 ± 10.5 | 26.7 ± 26.7 | 70.2 ± 23.5 | 0.5 ± 0.5 | 0.0 | 0.00 |
| reduced (both stages) | 1.184 ± 0.001 | 0 ± 0 | -2.40 ± 0.02 | 35.7 ± 10.5 | 26.7 ± 26.7 | 69.3 ± 22.7 | 0.5 ± 0.5 | 0.0 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S099.png)
