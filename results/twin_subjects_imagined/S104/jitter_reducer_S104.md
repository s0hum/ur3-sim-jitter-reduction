# Jitter reducer - S104 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S104.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.164 ± 0.027 | 193 ± 18 | -2.42 ± 0.00 | -17.3 | 31.3 ± 21.4 | 66.2 ± 19.7 | 4.9 ± 2.0 | 31.5 ± 10.5 | 1.03 ± 1.03 |
| decision filter only | 1.147 ± 0.030 | 166 ± 16 | -2.48 ± 0.06 | -17.8 ± 0.5 | 31.2 ± 24.0 | 64.6 ± 20.4 | 5.9 | 22.9 ± 6.8 | 1.15 ± 1.15 |
| command reducer only | 1.107 ± 0.015 | 2 ± 0 | -2.51 ± 0.00 | -9.4 ± 2.5 | 26.5 ± 20.3 | 60.3 ± 17.9 | 17.1 ± 1.5 | 21.5 ± 6.3 | 1.28 ± 1.10 |
| reduced (both stages) | 1.107 ± 0.021 | 2 ± 0 | -2.45 ± 0.01 | -10.5 ± 1.0 | 27.8 ± 22.9 | 60.8 ± 19.1 | 15.6 | 19.3 ± 5.1 | 1.34 ± 1.16 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S104.png)
