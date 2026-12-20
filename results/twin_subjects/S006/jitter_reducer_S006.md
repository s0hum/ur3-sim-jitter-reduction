# Jitter reducer - S006 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S006.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.981 ± 0.029 | 163 ± 6 | -2.71 ± 0.22 | -17.9 ± 0.3 | 15.2 ± 0.9 | 52.8 ± 8.2 | 7.8 ± 2.9 | 21.5 ± 1.5 | 0.62 ± 0.56 |
| decision filter only | 0.976 ± 0.048 | 139 ± 3 | -2.67 ± 0.25 | -17.6 ± 0.3 | 15.1 ± 2.0 | 51.5 ± 10.1 | 6.8 ± 2.9 | 16.3 ± 0.2 | 0.98 ± 0.95 |
| command reducer only | 0.929 ± 0.036 | 2 ± 0 | -2.17 ± 0.03 | -10.3 ± 0.3 | 13.0 ± 1.7 | 45.5 ± 5.6 | 8.8 | 13.2 | 1.56 ± 1.36 |
| reduced (both stages) | 0.936 ± 0.057 | 1 ± 0 | -2.16 ± 0.02 | -10.2 ± 0.3 | 13.3 ± 3.0 | 45.9 ± 8.6 | 8.3 ± 1.5 | 13.7 ± 1.0 | 1.56 ± 1.36 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S006.png)
