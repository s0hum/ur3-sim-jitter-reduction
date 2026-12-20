# Jitter reducer - S089 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S089.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.963 ± 0.102 | 176 ± 18 | -2.46 ± 0.02 | -17.3 ± 0.0 | 28.1 ± 25.4 | 49.2 ± 29.8 | 3.0 | 20.0 ± 4.4 | 1.84 ± 0.09 |
| decision filter only | 0.961 ± 0.100 | 163 ± 16 | -2.48 ± 0.04 | -17.4 ± 0.1 | 27.5 ± 24.8 | 47.8 ± 28.7 | 4.4 ± 0.5 | 16.3 ± 2.7 | 0.85 ± 0.85 |
| command reducer only | 0.916 ± 0.083 | 2 ± 0 | -2.25 ± 0.12 | -10.9 ± 0.9 | 23.9 ± 21.9 | 39.2 ± 22.2 | 16.8 ± 1.0 | 13.4 ± 1.7 | 0.86 ± 0.86 |
| reduced (both stages) | 0.924 ± 0.080 | 2 ± 0 | -2.25 ± 0.13 | -10.7 ± 1.1 | 23.6 ± 21.2 | 39.4 ± 22.6 | 16.3 ± 0.5 | 13.2 ± 2.0 | 0.91 ± 0.91 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S089.png)
