# Jitter reducer - S090 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S090.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.111 ± 0.009 | 203 ± 18 | -2.86 ± 0.02 | -17.9 ± 0.1 | 17.8 ± 13.8 | 68.2 ± 14.3 | 13.2 ± 0.5 | 35.9 ± 7.6 | 0.84 ± 0.02 |
| decision filter only | 1.130 ± 0.040 | 95 ± 4 | -2.52 ± 0.10 | -17.4 ± 0.2 | 10.1 ± 10.1 | 61.7 ± 10.3 | 1.0 ± 1.0 | 7.1 ± 0.7 | 2.60 |
| command reducer only | 1.021 ± 0.021 | 1 ± 0 | -2.33 ± 0.07 | -10.3 ± 0.0 | 13.9 ± 13.0 | 59.8 ± 13.5 | 18.5 ± 1.0 | 19.5 ± 2.0 | 0.85 ± 0.27 |
| reduced (both stages) | 1.117 ± 0.053 | 1 ± 0 | -2.44 ± 0.22 | -5.3 ± 1.7 | 7.7 ± 7.7 | 58.7 ± 6.7 | 4.9 ± 1.0 | 7.1 ± 0.7 | 1.81 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S090.png)
