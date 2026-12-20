# Fair comparison and trial-level statistics - S093 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 92.1 | -2.37 | 18.2 | 0.33 | 47.2 | 29.1 | 7.3 | 12.4 | 1.81 |
| Butterworth, Phase 5 params | 0.894 | 1.2 | -2.08 | 16.5 | 0.32 | 43.8 | 27.2 | 7.8 | 11.4 | 2.93 |
| Butterworth, re-tuned on the same sim logs | 0.885 | 0.7 | -2.04 | 16.0 | 0.31 | 42.7 | 26.6 | 7.3 | 11.4 | 2.57 |
| learned, command history only | 0.956 | 5.4 | -2.29 | 21.8 | 0.33 | 57.4 | 35.6 | 8.3 | 12.4 | 1.99 |
| learned, decoder probs only | 1.096 | 7.9 | -2.52 | 33.0 | 0.41 | 81.4 | 48.4 | 8.8 | 18.7 | 0.95 |
| learned, probs + command (deployed) | 1.013 | 8.2 | -2.68 | 39.9 | 0.52 | 77.2 | 37.3 | 11.2 | 19.9 | 1.26 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.059 | [-0.036, +0.164] |  |
| learned - reduced | correct direction % | +15.569 | [+1.883, +29.035] | ✓ |
| learned - reduced | direction precision | +0.055 | [-0.152, +0.252] |  |
| learned - reduced | moving during cue % | +22.400 | [+8.933, +37.050] | ✓ |
| learned - reduced | wrong direction % | +6.831 | [-5.767, +20.605] |  |
| learned - reduced | latency s | -0.310 | [-1.162, +0.472] |  |
| learned - reduced | false starts / trial | +0.533 | [+0.067, +1.100] | ✗ |
| learned - reduced | RMS jerk | +7.290 | [-2.603, +17.529] |  |
| learned - raw | tracking NRMSE | +0.036 | [-0.058, +0.139] |  |
| learned - raw | correct direction % | +13.134 | [+0.727, +25.670] | ✓ |
| learned - raw | direction precision | +0.068 | [-0.105, +0.232] |  |
| learned - raw | moving during cue % | +17.042 | [+2.682, +32.770] | ✓ |
| learned - raw | wrong direction % | +3.907 | [-9.194, +18.363] |  |
| learned - raw | latency s | -0.751 | [-1.607, -0.011] | ✓ |
| learned - raw | false starts / trial | +0.533 | [+0.067, +1.067] | ✗ |
| learned - raw | RMS jerk | -48.316 | [-59.790, -36.755] | ✓ |
| reduced - raw | tracking NRMSE | -0.023 | [-0.046, -0.000] | ✓ |
| reduced - raw | correct direction % | -2.435 | [-4.998, -0.028] | ✗ |
| reduced - raw | direction precision | +0.004 | [-0.032, +0.039] |  |
| reduced - raw | moving during cue % | -5.359 | [-8.811, -1.873] | ✗ |
| reduced - raw | wrong direction % | -2.924 | [-6.348, +0.363] |  |
| reduced - raw | latency s | +0.198 | [-0.298, +0.531] |  |
| reduced - raw | false starts / trial | +0.000 | [-0.233, +0.267] |  |
| reduced - raw | RMS jerk | -55.607 | [-67.727, -43.130] | ✓ |

One subject (S093), two held-out runs, simulation only.
