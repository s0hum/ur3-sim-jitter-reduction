# Fair comparison and trial-level statistics - S080 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.929 | 121.1 | -2.98 | 12.5 | 0.34 | 47.0 | 34.5 | 6.8 | 21.8 | 2.63 |
| Butterworth, Phase 5 params | 0.887 | 1.6 | -2.18 | 10.8 | 0.38 | 39.8 | 29.0 | 10.7 | 13.1 | 2.59 |
| Butterworth, re-tuned on the same sim logs | 0.901 | 1.3 | -2.09 | 10.0 | 0.36 | 38.7 | 28.7 | 9.3 | 13.1 | 2.28 |
| learned, command history only | 1.087 | 10.5 | -2.68 | 18.1 | 0.21 | 86.1 | 68.0 | 28.8 | 29.1 | 0.00 |
| learned, decoder probs only | 1.134 | 7.0 | -2.49 | 18.4 | 0.20 | 91.2 | 72.8 | 15.1 | 12.4 | 0.60 |
| learned, probs + command (deployed) | 1.126 | 8.5 | -2.61 | 16.9 | 0.19 | 89.7 | 72.8 | 19.0 | 22.1 | 0.67 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.073 | [+0.005, +0.148] | ✗ |
| learned - reduced | correct direction % | -2.094 | [-8.981, +4.411] |  |
| learned - reduced | direction precision | -0.114 | [-0.277, +0.034] |  |
| learned - reduced | moving during cue % | +14.847 | [+3.479, +26.870] | ✓ |
| learned - reduced | wrong direction % | +16.941 | [+6.389, +28.180] | ✗ |
| learned - reduced | latency s | -1.192 | [-2.236, +0.040] |  |
| learned - reduced | false starts / trial | +0.733 | [+0.300, +1.167] | ✗ |
| learned - reduced | RMS jerk | +6.875 | [+0.445, +13.690] | ✗ |
| learned - raw | tracking NRMSE | +0.043 | [-0.024, +0.116] |  |
| learned - raw | correct direction % | -4.281 | [-11.065, +1.839] |  |
| learned - raw | direction precision | -0.110 | [-0.259, +0.024] |  |
| learned - raw | moving during cue % | +7.960 | [-3.549, +20.045] |  |
| learned - raw | wrong direction % | +12.242 | [+1.740, +23.225] | ✗ |
| learned - raw | latency s | -0.683 | [-1.633, +0.430] |  |
| learned - raw | false starts / trial | +1.033 | [+0.600, +1.467] | ✗ |
| learned - raw | RMS jerk | -77.953 | [-92.385, -61.986] | ✓ |
| reduced - raw | tracking NRMSE | -0.030 | [-0.051, -0.009] | ✓ |
| reduced - raw | correct direction % | -2.187 | [-4.409, +0.079] |  |
| reduced - raw | direction precision | -0.001 | [-0.031, +0.035] |  |
| reduced - raw | moving during cue % | -6.886 | [-11.509, -2.095] | ✗ |
| reduced - raw | wrong direction % | -4.699 | [-9.036, -0.197] | ✓ |
| reduced - raw | latency s | +0.473 | [+0.295, +0.640] | ✗ |
| reduced - raw | false starts / trial | +0.300 | [+0.000, +0.600] |  |
| reduced - raw | RMS jerk | -84.828 | [-100.024, -69.281] | ✓ |

One subject (S080), two held-out runs, simulation only.
