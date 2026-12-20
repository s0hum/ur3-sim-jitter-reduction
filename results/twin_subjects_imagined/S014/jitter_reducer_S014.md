# Jitter reducer - S014 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S014.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 3}`
- command reducer: gate 0.1 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.122 ± 0.008 | 185 ± 3 | -2.50 ± 0.08 | -17.5 ± 0.3 | 23.8 ± 18.9 | 61.6 ± 19.9 | 2.9 ± 1.0 | 26.8 ± 1.0 | 0.95 ± 0.19 |
| decision filter only | 1.113 ± 0.018 | 142 ± 2 | -2.51 ± 0.00 | -17.4 ± 0.0 | 20.7 ± 16.3 | 55.9 ± 21.1 | 2.0 | 16.3 ± 0.2 | 1.04 ± 0.74 |
| command reducer only | 1.060 ± 0.009 | 2 ± 0 | -2.41 ± 0.07 | -11.6 ± 0.4 | 19.9 ± 14.4 | 52.1 ± 18.4 | 15.6 | 18.8 ± 1.7 | 0.78 ± 0.78 |
| reduced (both stages) | 1.079 ± 0.017 | 1 ± 0 | -2.55 ± 0.18 | -10.6 ± 0.5 | 18.1 ± 13.2 | 50.9 ± 19.1 | 11.7 ± 1.0 | 16.1 ± 0.5 | 0.75 ± 0.69 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S014.png)
