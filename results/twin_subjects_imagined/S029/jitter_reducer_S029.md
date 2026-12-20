# Jitter reducer - S029 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S029.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.6, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.836 ± 0.037 | 122 ± 1 | -2.48 ± 0.01 | -17.6 ± 0.2 | 51.0 ± 5.5 | 16.5 ± 3.6 | 4.3 ± 2.4 | 16.9 ± 0.5 | 2.08 ± 0.08 |
| decision filter only | 0.795 ± 0.036 | 104 ± 6 | -2.61 ± 0.04 | -17.9 ± 0.1 | 46.4 ± 6.0 | 11.2 ± 5.2 | 8.2 ± 2.4 | 11.1 ± 1.0 | 2.15 ± 0.05 |
| command reducer only | 0.840 ± 0.039 | 1 ± 0 | -2.14 ± 0.09 | -8.9 ± 0.6 | 44.8 ± 4.7 | 16.9 ± 4.7 | 3.8 ± 1.0 | 14.0 ± 0.5 | 2.38 ± 0.10 |
| reduced (both stages) | 0.805 ± 0.038 | 1 ± 0 | -2.10 ± 0.07 | -8.9 ± 0.4 | 40.4 ± 4.5 | 11.0 ± 6.7 | 4.8 | 9.0 ± 0.2 | 2.47 ± 0.05 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S029.png)
