# Fair comparison and trial-level statistics - S075 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.039 | 162.6 | -2.51 | 6.7 | 0.12 | 64.0 | 57.3 | 11.7 | 34.4 | 2.56 |
| Butterworth, Phase 5 params | 0.963 | 2.1 | -2.47 | 6.2 | 0.13 | 53.9 | 47.7 | 20.0 | 21.3 | 0.91 |
| Butterworth, re-tuned on the same sim logs | 0.940 | 1.3 | -2.70 | 6.3 | 0.14 | 50.5 | 44.2 | 17.6 | 17.2 | 0.96 |
| learned, command history only | 0.955 | 1.2 | -2.68 | 5.4 | 0.12 | 51.3 | 45.9 | 16.1 | 15.3 | 0.41 |
| learned, decoder probs only | 1.077 | 1.1 | -2.81 | 2.5 | 0.04 | 72.7 | 70.2 | 15.6 | 14.3 | 0.72 |
| learned, probs + command (deployed) | 1.064 | 1.1 | -2.53 | 2.6 | 0.04 | 69.6 | 67.0 | 18.0 | 12.8 | 2.44 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.010 | [-0.064, +0.077] |  |
| learned - reduced | correct direction % | +1.375 | [-2.208, +6.383] |  |
| learned - reduced | direction precision | +0.036 | [-0.022, +0.109] |  |
| learned - reduced | moving during cue % | +6.549 | [-11.040, +23.100] |  |
| learned - reduced | wrong direction % | +5.173 | [-11.919, +21.618] |  |
| learned - reduced | latency s | -0.333 | [-1.960, +0.760] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.433, +0.233] |  |
| learned - reduced | RMS jerk | -4.313 | [-13.412, +4.740] |  |
| learned - raw | tracking NRMSE | -0.059 | [-0.133, +0.014] |  |
| learned - raw | correct direction % | -0.383 | [-4.214, +4.172] |  |
| learned - raw | direction precision | -0.017 | [-0.130, +0.083] |  |
| learned - raw | moving during cue % | -5.821 | [-24.196, +12.120] |  |
| learned - raw | wrong direction % | -5.439 | [-23.903, +12.389] |  |
| learned - raw | latency s | -0.060 | [-1.620, +0.760] |  |
| learned - raw | false starts / trial | +0.400 | [+0.033, +0.767] | ✗ |
| learned - raw | RMS jerk | -126.770 | [-144.809, -108.192] | ✓ |
| reduced - raw | tracking NRMSE | -0.069 | [-0.096, -0.040] | ✓ |
| reduced - raw | correct direction % | -1.758 | [-3.632, -0.167] | ✗ |
| reduced - raw | direction precision | -0.014 | [-0.046, +0.012] |  |
| reduced - raw | moving during cue % | -12.370 | [-17.174, -7.551] | ✗ |
| reduced - raw | wrong direction % | -10.612 | [-15.151, -6.039] | ✓ |
| reduced - raw | latency s | -0.468 | [-2.004, +0.396] |  |
| reduced - raw | false starts / trial | +0.500 | [+0.133, +0.867] | ✗ |
| reduced - raw | RMS jerk | -122.457 | [-140.824, -104.384] | ✓ |

One subject (S075), two held-out runs, simulation only.
