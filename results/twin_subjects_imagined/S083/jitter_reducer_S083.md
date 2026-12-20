# Jitter reducer - S083 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S083.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.158 ± 0.016 | 181 ± 17 | -2.52 ± 0.03 | -17.9 ± 0.1 | 18.3 ± 12.5 | 71.3 ± 16.0 | 7.1 ± 0.5 | 30.0 ± 6.5 | 2.07 ± 0.64 |
| decision filter only | 1.111 ± 0.009 | 125 ± 1 | -2.81 ± 0.15 | -18.2 ± 0.1 | 13.6 ± 13.1 | 62.6 ± 11.2 | 8.5 ± 1.9 | 13.2 ± 0.2 | 2.54 ± 1.24 |
| command reducer only | 1.111 ± 0.005 | 2 ± 0 | -2.43 ± 0.05 | -10.4 ± 0.8 | 15.8 ± 11.0 | 66.0 ± 12.9 | 13.7 ± 1.4 | 20.9 ± 2.6 | 1.65 ± 0.03 |
| reduced (both stages) | 1.085 ± 0.010 | 1 ± 0 | -2.53 ± 0.15 | -9.4 ± 1.1 | 12.3 ± 12.3 | 59.5 ± 9.5 | 10.4 ± 0.9 | 11.3 ± 0.7 | 1.58 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S083.png)
