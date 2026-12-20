# Fair comparison and trial-level statistics - S095 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.957 | 118.3 | -2.78 | 37.2 | 0.56 | 64.9 | 27.6 | 7.5 | 18.8 | 0.50 |
| Butterworth, Phase 5 params | 0.883 | 0.4 | -2.28 | 32.4 | 0.55 | 56.0 | 23.6 | 11.2 | 11.0 | 1.43 |
| Butterworth, re-tuned on the same sim logs | 0.888 | 0.4 | -2.53 | 31.9 | 0.54 | 56.0 | 24.0 | 11.7 | 11.0 | 1.49 |
| learned, command history only | 0.807 | 0.3 | -2.12 | 20.2 | 0.50 | 37.1 | 16.9 | 7.9 | 4.5 | 1.04 |
| learned, decoder probs only | 0.952 | 0.3 | -2.19 | 46.8 | 0.63 | 70.7 | 23.9 | 7.5 | 5.7 | 0.07 |
| learned, probs + command (deployed) | 0.930 | 0.3 | -2.42 | 36.0 | 0.55 | 57.6 | 21.7 | 10.3 | 6.7 | 0.14 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.067 | [-0.120, -0.018] | ✓ |
| learned - reduced | correct direction % | -1.747 | [-9.963, +6.824] |  |
| learned - reduced | direction precision | -0.046 | [-0.236, +0.128] |  |
| learned - reduced | moving during cue % | -12.801 | [-22.837, -2.688] | ✗ |
| learned - reduced | wrong direction % | -11.054 | [-18.590, -4.492] | ✓ |
| learned - reduced | latency s | +0.006 | [-0.258, +0.305] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.233, +0.367] |  |
| learned - reduced | RMS jerk | -3.192 | [-11.868, +5.595] |  |
| learned - raw | tracking NRMSE | -0.177 | [-0.245, -0.114] | ✓ |
| learned - raw | correct direction % | -8.799 | [-22.734, +6.172] |  |
| learned - raw | direction precision | +0.004 | [-0.200, +0.209] |  |
| learned - raw | moving during cue % | -26.056 | [-41.079, -10.996] | ✗ |
| learned - raw | wrong direction % | -17.257 | [-25.938, -9.694] | ✓ |
| learned - raw | latency s | +0.555 | [+0.225, +0.922] | ✗ |
| learned - raw | false starts / trial | +0.167 | [-0.167, +0.500] |  |
| learned - raw | RMS jerk | -82.216 | [-102.154, -62.641] | ✓ |
| reduced - raw | tracking NRMSE | -0.109 | [-0.178, -0.042] | ✓ |
| reduced - raw | correct direction % | -7.052 | [-14.821, +0.797] |  |
| reduced - raw | direction precision | +0.039 | [-0.073, +0.166] |  |
| reduced - raw | moving during cue % | -13.255 | [-22.350, -4.270] | ✗ |
| reduced - raw | wrong direction % | -6.203 | [-13.543, +1.318] |  |
| reduced - raw | latency s | +0.896 | [+0.397, +1.343] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.200, +0.433] |  |
| reduced - raw | RMS jerk | -79.023 | [-99.735, -59.156] | ✓ |

One subject (S095), two held-out runs, simulation only.
