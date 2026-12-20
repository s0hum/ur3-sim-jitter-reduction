# Fair comparison and trial-level statistics - S014 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.073 | 142.3 | -2.93 | 18.2 | 0.26 | 68.5 | 50.2 | 8.8 | 25.7 | 1.06 |
| Butterworth, Phase 5 params | 1.013 | 1.8 | -2.56 | 15.8 | 0.27 | 58.5 | 42.7 | 16.1 | 17.7 | 0.65 |
| Butterworth, re-tuned on the same sim logs | 0.990 | 1.1 | -2.43 | 14.8 | 0.27 | 54.7 | 39.8 | 15.1 | 16.5 | 0.91 |
| learned, command history only | 1.133 | 9.2 | -2.79 | 18.4 | 0.23 | 77.6 | 59.2 | 20.5 | 31.5 | 1.23 |
| learned, decoder probs only | 0.759 | 3.1 | -1.66 | 2.5 | 0.27 | 10.0 | 7.5 | 4.4 | 2.2 | 1.51 |
| learned, probs + command (deployed) | 0.855 | 6.1 | -2.62 | 9.8 | 0.28 | 36.1 | 26.3 | 13.2 | 13.8 | 0.48 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.193 | [-0.252, -0.134] | ✓ |
| learned - reduced | correct direction % | -9.503 | [-17.164, -2.214] | ✗ |
| learned - reduced | direction precision | -0.135 | [-0.354, +0.084] |  |
| learned - reduced | moving during cue % | -30.137 | [-40.334, -20.632] | ✗ |
| learned - reduced | wrong direction % | -20.634 | [-31.843, -9.816] | ✓ |
| learned - reduced | latency s | +0.212 | [-0.232, +0.840] |  |
| learned - reduced | false starts / trial | -0.167 | [-0.534, +0.233] |  |
| learned - reduced | RMS jerk | -12.813 | [-22.526, -2.503] | ✓ |
| learned - raw | tracking NRMSE | -0.263 | [-0.335, -0.192] | ✓ |
| learned - raw | correct direction % | -13.162 | [-22.010, -4.000] | ✗ |
| learned - raw | direction precision | -0.103 | [-0.327, +0.123] |  |
| learned - raw | moving during cue % | -45.244 | [-54.869, -35.520] | ✗ |
| learned - raw | wrong direction % | -32.082 | [-43.914, -19.871] | ✓ |
| learned - raw | latency s | -0.336 | [-1.252, +0.364] |  |
| learned - raw | false starts / trial | +0.233 | [-0.200, +0.667] |  |
| learned - raw | RMS jerk | -114.972 | [-128.488, -101.196] | ✓ |
| reduced - raw | tracking NRMSE | -0.070 | [-0.109, -0.032] | ✓ |
| reduced - raw | correct direction % | -3.660 | [-7.909, +0.336] |  |
| reduced - raw | direction precision | +0.026 | [-0.023, +0.077] |  |
| reduced - raw | moving during cue % | -15.108 | [-21.729, -8.564] | ✗ |
| reduced - raw | wrong direction % | -11.448 | [-17.548, -4.964] | ✓ |
| reduced - raw | latency s | +0.531 | [-0.008, +0.928] |  |
| reduced - raw | false starts / trial | +0.400 | [+0.000, +0.800] |  |
| reduced - raw | RMS jerk | -102.159 | [-116.239, -87.892] | ✓ |

One subject (S014), two held-out runs, simulation only.
