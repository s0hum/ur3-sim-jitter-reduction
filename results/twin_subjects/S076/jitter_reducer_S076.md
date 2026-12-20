# Jitter reducer - S076 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S076.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [3, 5, 7, 9, 1]; evaluated on held-out runs [11, 13] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 0.7, "vote_n": 5, "threshold": 0.3, "dwell_k": 1}`
- command reducer: gate 0 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.123 ± 0.008 | 212 ± 13 | -2.45 ± 0.01 | -17.3 ± 0.0 | 24.2 ± 19.6 | 57.6 ± 19.2 | 5.8 | 32.2 ± 1.0 | 0.67 ± 0.67 |
| decision filter only | 1.121 ± 0.010 | 189 ± 14 | -2.44 ± 0.02 | -17.3 ± 0.0 | 24.2 ± 19.8 | 57.1 ± 19.5 | 4.4 ± 0.5 | 25.6 ± 1.2 | 1.33 ± 0.05 |
| command reducer only | 1.055 ± 0.010 | 2 ± 0 | -2.37 ± 0.16 | -12.0 ± 0.4 | 19.3 ± 14.6 | 47.6 ± 15.1 | 20.0 ± 4.4 | 22.4 ± 1.5 | 1.48 ± 0.04 |
| reduced (both stages) | 1.071 ± 0.010 | 2 ± 0 | -2.41 ± 0.16 | -11.8 ± 0.6 | 19.6 ± 14.9 | 49.0 ± 16.2 | 18.5 ± 4.9 | 21.0 ± 2.4 | 1.54 ± 0.10 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S076.png)
