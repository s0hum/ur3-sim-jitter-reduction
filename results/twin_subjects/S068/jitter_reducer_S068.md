# Jitter reducer - S068 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S068.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.956 ± 0.163 | 158 ± 15 | -2.46 ± 0.03 | -17.3 ± 0.0 | 29.3 ± 14.1 | 31.6 ± 19.0 | 1.0 | 20.7 ± 5.6 | 1.91 ± 0.05 |
| decision filter only | 0.959 ± 0.156 | 138 ± 15 | -2.47 ± 0.05 | -17.3 ± 0.0 | 27.4 ± 13.1 | 28.9 ± 17.2 | 0.5 ± 0.5 | 16.1 ± 5.4 | 2.10 ± 0.10 |
| command reducer only | 0.929 ± 0.151 | 3 ± 0 | -2.23 ± 0.07 | -11.4 ± 0.1 | 25.6 ± 13.0 | 27.9 ± 17.4 | 6.8 ± 1.0 | 16.8 ± 4.6 | 2.05 ± 0.05 |
| reduced (both stages) | 0.942 ± 0.142 | 3 ± 0 | -2.20 ± 0.07 | -11.0 ± 0.1 | 23.8 ± 11.7 | 25.9 ± 16.2 | 5.4 ± 0.5 | 13.4 ± 4.6 | 2.26 ± 0.04 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S068.png)
