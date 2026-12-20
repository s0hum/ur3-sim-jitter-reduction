# Jitter reducer - S056 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S056.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.4, "dwell_k": 3}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.120 ± 0.011 | 186 ± 2 | -2.59 ± 0.07 | -18.0 ± 0.3 | 25.3 ± 25.3 | 58.5 ± 16.0 | 6.8 ± 1.0 | 22.7 ± 0.2 | 0.20 |
| decision filter only | 1.133 ± 0.054 | 118 ± 3 | -2.52 ± 0.05 | -17.6 ± 0.1 | 21.0 ± 21.0 | 51.3 ± 3.7 | 2.9 | 8.5 ± 1.2 | 0.76 |
| command reducer only | 1.065 ± 0.017 | 2 ± 0 | -2.54 ± 0.09 | -11.2 ± 0.6 | 22.3 ± 22.3 | 51.2 ± 11.9 | 17.1 ± 0.5 | 14.6 ± 1.5 | 0.78 |
| reduced (both stages) | 1.119 ± 0.062 | 1 ± 0 | -2.62 ± 0.25 | -10.1 ± 0.4 | 18.1 ± 18.1 | 49.1 ± 2.7 | 9.8 ± 2.9 | 8.5 ± 1.2 | 1.24 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S056.png)
