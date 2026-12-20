# Jitter reducer - S012 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S012.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.3, "vote_n": 5, "threshold": 0.5, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.066 ± 0.126 | 166 ± 17 | -2.58 ± 0.00 | -17.9 ± 0.1 | 32.0 ± 31.6 | 57.3 ± 36.2 | 6.3 ± 3.4 | 18.0 ± 5.4 | 1.53 ± 1.53 |
| decision filter only | 1.035 ± 0.114 | 107 ± 9 | -2.64 ± 0.01 | -18.0 ± 0.0 | 29.2 ± 29.2 | 52.0 ± 33.1 | 11.2 ± 2.4 | 12.0 ± 1.7 | 1.30 |
| command reducer only | 1.028 ± 0.109 | 2 ± 0 | -2.45 ± 0.02 | -10.0 ± 0.0 | 29.3 ± 29.3 | 52.1 ± 31.4 | 16.6 ± 2.9 | 14.9 ± 3.7 | 1.28 |
| reduced (both stages) | 1.029 ± 0.099 | 1 ± 0 | -2.37 ± 0.03 | -7.1 ± 2.3 | 27.1 ± 27.1 | 50.8 ± 30.8 | 11.2 ± 1.5 | 11.0 ± 1.7 | 1.42 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S012.png)
