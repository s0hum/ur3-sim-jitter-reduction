# Jitter reducer - S031 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S031.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.947 ± 0.050 | 169 ± 11 | -2.64 ± 0.19 | -17.6 ± 0.2 | 34.0 ± 13.1 | 37.2 ± 11.6 | 3.4 ± 0.5 | 24.9 ± 2.9 | 1.77 ± 0.39 |
| decision filter only | 0.944 ± 0.053 | 170 ± 10 | -2.64 ± 0.20 | -17.6 ± 0.3 | 34.0 ± 13.1 | 37.0 ± 11.8 | 3.4 ± 0.5 | 24.9 ± 2.9 | 1.77 ± 0.39 |
| command reducer only | 0.905 ± 0.032 | 2 ± 0 | -2.21 ± 0.06 | -10.8 ± 0.6 | 29.2 ± 12.6 | 30.8 ± 9.5 | 7.8 ± 1.0 | 18.0 ± 2.4 | 2.12 ± 0.30 |
| reduced (both stages) | 0.902 ± 0.034 | 2 ± 0 | -2.22 ± 0.06 | -10.8 ± 0.6 | 29.2 ± 12.6 | 30.8 ± 9.5 | 7.8 ± 1.0 | 18.0 ± 2.4 | 2.12 ± 0.30 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S031.png)
