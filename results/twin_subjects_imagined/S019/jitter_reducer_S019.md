# Jitter reducer - S019 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S019.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.25 × decision Nyquist = 0.50 Hz (Wn = 0.020 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.2, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.50 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.153 ± 0.060 | 184 ± 16 | -2.43 ± 0.00 | -16.7 | 32.0 ± 32.0 | 67.7 ± 31.7 | 1.0 | 22.4 ± 3.9 | 0.00 |
| decision filter only | 1.142 ± 0.069 | 121 ± 12 | -2.43 | nan | 32.9 ± 32.9 | 67.1 ± 32.9 | 1.0 | 9.8 ± 2.0 | 0.00 |
| command reducer only | 1.080 ± 0.047 | 1 ± 0 | -2.57 ± 0.09 | -6.1 ± 2.9 | 28.9 ± 28.9 | 55.1 ± 24.5 | 15.1 ± 2.4 | 11.2 ± 2.4 | 0.00 |
| reduced (both stages) | 1.118 ± 0.054 | 1 ± 0 | -2.46 ± 0.01 | -2.2 ± 1.5 | 30.7 ± 30.7 | 63.3 ± 29.6 | 9.8 ± 2.9 | 7.8 ± 2.0 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S019.png)
