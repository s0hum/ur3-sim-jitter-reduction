# Fair comparison and trial-level statistics - S008 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 107.4 | -2.83 | 23.2 | 0.50 | 38.5 | 15.3 | 13.7 | 14.3 | 1.00 |
| Butterworth, Phase 5 params | 0.820 | 0.8 | -2.11 | 19.2 | 0.44 | 34.0 | 14.8 | 12.2 | 9.0 | 0.76 |
| Butterworth, re-tuned on the same sim logs | 0.811 | 0.4 | -1.99 | 18.1 | 0.46 | 32.3 | 14.2 | 9.8 | 7.0 | 0.81 |
| learned, command history only | 0.763 | 0.2 | -1.75 | 14.6 | 0.36 | 24.2 | 9.6 | 4.9 | 4.1 | 1.82 |
| learned, decoder probs only | 0.919 | 0.3 | -2.15 | 28.8 | 0.55 | 52.6 | 23.8 | 9.8 | 7.5 | 1.89 |
| learned, probs + command (deployed) | 0.912 | 0.3 | -2.22 | 39.9 | 0.63 | 63.1 | 23.2 | 7.8 | 8.0 | 1.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.009 | [-0.098, +0.084] |  |
| learned - reduced | correct direction % | +7.204 | [-0.449, +15.193] |  |
| learned - reduced | direction precision | +0.056 | [-0.095, +0.226] |  |
| learned - reduced | moving during cue % | +8.598 | [-4.134, +21.782] |  |
| learned - reduced | wrong direction % | +1.394 | [-9.224, +12.953] |  |
| learned - reduced | latency s | +0.145 | [-0.218, +0.516] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.167, +0.433] |  |
| learned - reduced | RMS jerk | +0.565 | [-7.420, +8.788] |  |
| learned - raw | tracking NRMSE | -0.026 | [-0.120, +0.075] |  |
| learned - raw | correct direction % | -0.555 | [-9.693, +8.985] |  |
| learned - raw | direction precision | +0.015 | [-0.172, +0.205] |  |
| learned - raw | moving during cue % | -0.260 | [-13.250, +13.447] |  |
| learned - raw | wrong direction % | +0.296 | [-10.761, +12.301] |  |
| learned - raw | latency s | +0.834 | [+0.412, +1.238] | ✗ |
| learned - raw | false starts / trial | -0.300 | [-0.733, +0.100] |  |
| learned - raw | RMS jerk | -76.372 | [-95.288, -56.471] | ✓ |
| reduced - raw | tracking NRMSE | -0.017 | [-0.054, +0.023] |  |
| reduced - raw | correct direction % | -7.759 | [-12.574, -3.194] | ✗ |
| reduced - raw | direction precision | -0.087 | [-0.171, -0.004] | ✗ |
| reduced - raw | moving during cue % | -8.858 | [-15.610, -2.587] | ✗ |
| reduced - raw | wrong direction % | -1.099 | [-5.996, +3.887] |  |
| reduced - raw | latency s | +0.727 | [+0.409, +1.058] | ✗ |
| reduced - raw | false starts / trial | -0.433 | [-0.867, -0.033] | ✓ |
| reduced - raw | RMS jerk | -76.937 | [-95.839, -58.043] | ✓ |

One subject (S008), two held-out runs, simulation only.
