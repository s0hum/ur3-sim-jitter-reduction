# Jitter reducer - S069 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S069.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.5 × decision Nyquist = 1.00 Hz (Wn = 0.040 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.0, "dwell_k": 1}`
- command reducer: gate 0.2 s, Butterworth order 2 at 1.00 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.961 ± 0.031 | 159 ± 20 | -2.60 ± 0.11 | -17.6 ± 0.2 | 20.3 ± 10.2 | 44.6 ± 6.7 | 2.9 | 22.9 ± 4.9 | 2.04 ± 0.42 |
| decision filter only | 0.961 ± 0.034 | 145 ± 23 | -2.62 ± 0.10 | -17.6 ± 0.2 | 19.5 ± 9.3 | 43.7 ± 6.2 | 2.4 ± 0.5 | 19.8 ± 5.1 | 2.14 ± 0.44 |
| command reducer only | 0.936 ± 0.041 | 3 ± 0 | -2.40 ± 0.01 | -11.4 ± 0.3 | 15.9 ± 5.2 | 37.2 ± 3.5 | 6.3 ± 0.5 | 18.8 ± 2.7 | 2.50 ± 0.47 |
| reduced (both stages) | 0.940 ± 0.042 | 3 ± 0 | -2.33 ± 0.03 | -11.1 ± 0.4 | 15.8 ± 5.0 | 37.0 ± 3.4 | 5.4 ± 0.5 | 17.8 ± 3.2 | 2.54 ± 0.44 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S069.png)
