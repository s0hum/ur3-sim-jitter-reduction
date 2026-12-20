# Jitter reducer - S067 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S067.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.15 × decision Nyquist = 0.30 Hz (Wn = 0.012 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 6}`
- command reducer: gate 0.4 s, Butterworth order 2 at 0.30 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.062 ± 0.153 | 117 ± 8 | -2.68 ± 0.25 | -18.0 | 7.6 ± 7.6 | 57.9 ± 42.1 | 6.3 ± 5.4 | 6.8 ± 1.0 | 0.43 |
| decision filter only | 1.036 ± 0.174 | 51 ± 10 | -2.62 ± 0.19 | -17.5 ± 0.2 | 9.6 ± 9.6 | 55.4 ± 44.3 | 1.5 ± 1.5 | 1.0 | 0.00 |
| command reducer only | 1.014 ± 0.167 | 0 ± 0 | -2.33 ± 0.07 | 9.4 ± 17.1 | 7.4 ± 7.4 | 52.9 ± 40.5 | 4.4 ± 3.4 | 1.5 ± 0.5 | 0.00 |
| reduced (both stages) | 1.016 ± 0.187 | 0 ± 0 | -2.13 ± 0.27 | 16.1 ± 23.1 | 10.6 ± 10.6 | 53.9 ± 42.9 | 1.5 ± 1.5 | 0.7 ± 0.2 | 0.38 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S067.png)
