# Jitter reducer - S064 (PhysioNet EEGMMIDB, real EEG)

Decoder: `csp_lda_S064.joblib` (5-class CSP+LDA). Reducer trained on blocked out-of-fold decoder output (4 blocks per run, guard gap) from runs [4, 6, 8, 10, 1]; evaluated on held-out runs [12, 14] with the real decoder output (mean ± sd across the held-out runs). No synthetic jitter is injected anywhere: the jitter is the decoder's own errors on real EEG.

## Rates and Nyquist

| stream | rate | Nyquist |
|---|---|---|
| EEG | 160 Hz | 80 Hz |
| decisions | 4 Hz | 2 Hz |
| commands | 50 Hz | 25 Hz |

Reducer low-pass: 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028 of the command Nyquist).

## Trained parameters

- decision filter: `{"mode": "full", "alpha": 1.0, "vote_n": 5, "threshold": 0.4, "dwell_k": 6}`
- command reducer: gate 0.2 s, Butterworth order 2 at 0.70 Hz
- jitter source: `real_decoder_output` (synthetic jitter: no)

## Held-out results

| condition | tracking NRMSE ↓ | RMS jerk (rad/s³) ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 1.204 ± 0.010 | 207 ± 8 | -2.44 ± 0.02 | -17.7 ± 0.3 | 24.4 ± 21.5 | 73.2 ± 22.3 | 4.9 ± 2.9 | 30.0 ± 1.7 | 1.37 ± 1.21 |
| decision filter only | 1.182 ± 0.007 | 99 ± 32 | -2.43 ± 0.01 | -17.2 ± 0.3 | 26.3 ± 26.3 | 70.4 ± 25.1 | 0.0 | 7.1 ± 4.1 | 0.00 |
| command reducer only | 1.136 ± 0.006 | 2 ± 0 | -2.50 ± 0.04 | -11.1 ± 1.1 | 21.3 ± 18.7 | 64.1 ± 20.8 | 18.5 ± 2.9 | 17.6 ± 3.4 | 0.53 ± 0.53 |
| reduced (both stages) | 1.161 ± 0.019 | 1 ± 0 | -2.41 ± 0.02 | 6.4 ± 7.6 | 25.5 ± 25.5 | 67.6 ± 25.7 | 7.3 ± 4.4 | 7.1 ± 4.1 | 0.00 |

Metrics are computed on the commanded joint velocities (what the controller receives). SPARC/LDLJ are per cue (+1 s decoder lag) on the pan/lift speed; they were not optimised. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

![example](jitter_reducer_S064.png)
