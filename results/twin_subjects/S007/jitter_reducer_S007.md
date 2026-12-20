# Jitter reducer - S007 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S007.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.6, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.809 ± 0.085 | 126 ± 6 | -2.56 ± 0.02 | -17.8 ± 0.1 | 49.1 ± 3.2 | 22.2 ± 11.5 | 8.5 ± 1.9 | 17.0 ± 1.7 | 1.75 ± 0.11 |
| decision filter only | 0.783 ± 0.071 | 128 ± 11 | -2.93 ± 0.02 | -18.3 ± 0.2 | 44.1 ± 2.6 | 17.8 ± 9.1 | 13.2 ± 3.8 | 15.4 ± 1.9 | 1.75 ± 0.11 |
| command reducer only | 0.798 ± 0.078 | 1 ± 0 | -2.20 ± 0.08 | -9.7 ± 0.6 | 44.4 ± 2.8 | 21.9 ± 11.6 | 5.7 ± 0.9 | 15.8 ± 1.4 | 2.12 ± 0.07 |
| reduced (both stages) | 0.770 ± 0.062 | 1 ± 0 | -2.24 ± 0.05 | -10.0 ± 0.5 | 39.8 ± 2.3 | 17.3 ± 8.6 | 9.0 ± 2.4 | 12.0 ± 1.0 | 2.23 ± 0.11 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S007.png)
