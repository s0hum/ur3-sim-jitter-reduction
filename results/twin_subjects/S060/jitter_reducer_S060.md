# Jitter reducer - S060 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S060.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.5, "vote_n": 5, "threshold": 0.4, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.962 ± 0.182 | 174 ± 36 | -2.45 ± 0.02 | -17.4 ± 0.1 | 38.2 ± 14.1 | 35.1 ± 24.2 | 5.4 ± 3.4 | 27.3 ± 13.2 | 1.94 ± 0.23 |
| decision filter only | 0.935 ± 0.144 | 139 ± 24 | -2.57 ± 0.01 | -17.8 ± 0.1 | 33.6 ± 13.3 | 28.7 ± 19.5 | 8.3 ± 3.4 | 18.8 ± 7.1 | 2.09 ± 0.34 |
| command reducer only | 0.911 ± 0.154 | 2 ± 0 | -2.33 ± 0.10 | -10.8 ± 1.1 | 32.6 ± 14.2 | 31.0 ± 22.1 | 14.1 ± 4.4 | 20.7 ± 9.0 | 2.08 ± 0.24 |
| reduced (both stages) | 0.902 ± 0.121 | 1 ± 0 | -2.73 ± 0.48 | -10.4 ± 0.9 | 30.3 ± 11.3 | 27.2 ± 19.1 | 15.6 ± 4.9 | 17.8 ± 6.1 | 2.28 ± 0.20 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S060.png)
