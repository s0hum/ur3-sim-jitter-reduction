# Jitter reducer - S035 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S035.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.4, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.881 ± 0.160 | 155 ± 16 | -2.43 ± 0.00 | -17.7 ± 0.0 | 45.6 ± 13.7 | 33.1 ± 15.2 | 8.0 ± 2.4 | 25.4 ± 5.3 | 1.20 ± 0.30 |
| decision filter only | 0.852 ± 0.150 | 110 ± 13 | -2.56 ± 0.05 | -18.0 ± 0.1 | 40.3 ± 12.7 | 27.1 ± 15.3 | 4.7 | 13.0 ± 3.8 | 1.77 ± 0.27 |
| command reducer only | 0.849 ± 0.143 | 2 ± 0 | -2.19 ± 0.10 | -9.5 ± 0.8 | 41.4 ± 12.0 | 29.8 ± 14.7 | 8.5 ± 1.9 | 18.2 ± 3.4 | 1.80 ± 0.20 |
| reduced (both stages) | 0.842 ± 0.134 | 1 ± 0 | -2.17 ± 0.12 | -9.0 ± 0.9 | 36.9 ± 12.3 | 26.2 ± 15.2 | 6.6 ± 0.9 | 11.8 ± 3.6 | 2.10 ± 0.28 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S035.png)
