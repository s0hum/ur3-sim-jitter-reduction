# Jitter reducer - S087 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S087.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.165 ± 0.068 | 199 ± 11 | -2.42 ± 0.00 | -17.3 | 11.1 ± 3.1 | 84.4 ± 6.9 | 5.9 ± 1.0 | 38.3 ± 2.7 | 2.11 ± 0.05 |
| decision filter only | 1.146 ± 0.082 | 151 ± 3 | -2.49 ± 0.06 | -17.8 ± 0.2 | 10.0 ± 1.6 | 78.5 ± 11.2 | 5.9 ± 1.0 | 21.5 | 0.61 ± 0.61 |
| command reducer only | 1.097 ± 0.081 | 2 ± 0 | -2.41 ± 0.02 | -11.9 ± 0.0 | 10.9 ± 2.5 | 72.2 ± 9.9 | 11.7 ± 1.0 | 27.6 ± 0.7 | 1.48 ± 0.23 |
| reduced (both stages) | 1.107 ± 0.087 | 2 ± 0 | -2.43 ± 0.04 | -11.4 ± 0.1 | 10.1 ± 0.7 | 72.2 ± 12.4 | 10.2 ± 0.5 | 19.3 ± 0.7 | 1.20 ± 1.20 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S087.png)
