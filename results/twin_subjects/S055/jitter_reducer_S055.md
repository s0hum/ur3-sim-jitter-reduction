# Jitter reducer - S055 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S055.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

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
| raw decoder (no reduction) | 1.024 ± 0.065 | 191 ± 16 | -2.56 ± 0.02 | -17.8 ± 0.1 | 21.8 ± 8.2 | 55.0 ± 18.4 | 9.3 ± 2.4 | 32.7 ± 5.9 | 1.42 ± 0.26 |
| decision filter only | 0.988 ± 0.065 | 150 ± 3 | -2.91 ± 0.07 | -18.4 ± 0.0 | 18.1 ± 9.4 | 45.9 ± 17.4 | 13.7 ± 3.9 | 20.0 | 1.62 ± 0.34 |
| command reducer only | 0.954 ± 0.063 | 2 ± 0 | -2.29 ± 0.06 | -11.1 ± 0.3 | 17.8 ± 9.1 | 45.3 ± 17.4 | 12.2 ± 1.5 | 21.0 ± 1.5 | 1.60 ± 0.22 |
| reduced (both stages) | 0.944 ± 0.069 | 2 ± 0 | -2.26 ± 0.06 | -10.6 ± 0.2 | 15.6 ± 9.2 | 40.7 ± 18.2 | 12.7 ± 2.0 | 15.6 | 2.30 ± 0.78 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S055.png)
