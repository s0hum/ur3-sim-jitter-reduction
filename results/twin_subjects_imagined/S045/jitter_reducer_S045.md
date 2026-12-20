# Jitter reducer - S045 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S045.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 0.899 ± 0.019 | 135 ± 12 | -2.51 ± 0.05 | -17.7 ± 0.2 | 20.8 ± 16.3 | 34.1 ± 15.9 | 5.4 ± 0.5 | 10.5 ± 2.7 | 2.00 ± 0.30 |
| decision filter only | 0.892 ± 0.024 | 113 ± 12 | -2.49 ± 0.06 | -17.6 ± 0.2 | 20.4 ± 16.7 | 32.2 ± 15.3 | 5.4 ± 2.4 | 8.3 ± 2.0 | 2.03 ± 0.27 |
| command reducer only | 0.851 ± 0.037 | 1 ± 0 | -2.05 ± 0.03 | -9.8 ± 0.0 | 18.6 ± 14.5 | 29.0 ± 17.1 | 9.3 ± 2.4 | 7.3 ± 1.0 | 2.42 ± 0.20 |
| reduced (both stages) | 0.860 ± 0.037 | 1 ± 0 | -1.95 ± 0.07 | -9.2 ± 0.1 | 18.6 ± 15.3 | 28.5 ± 16.4 | 6.8 ± 1.0 | 5.6 ± 1.7 | 2.42 ± 0.20 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S045.png)
