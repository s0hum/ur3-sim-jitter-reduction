# Fair comparison and trial-level statistics - S001 (gazebo)

5 training and 6 test sessions (gazebo). Arm response fitted on the training logs: delay 0 ms, tau 20 ms (R² 0.989).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same gazebo training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.843 | 73.0 | -2.50 | 16.6 | 0.41 | 40.7 | 24.1 | 16.8 | 16.2 | 2.37 |
| Butterworth, Phase 5 params | 0.816 | 1.4 | -2.25 | 14.3 | 0.39 | 36.7 | 22.4 | 10.7 | 10.7 | 2.59 |
| Butterworth, re-tuned on the same sim logs | 0.809 | 0.8 | -2.20 | 13.8 | 0.38 | 35.7 | 21.9 | 9.8 | 9.8 | 2.71 |
| learned, command history only | 0.759 | 0.2 | -2.07 | 5.8 | 0.54 | 15.4 | 9.6 | 5.1 | 3.3 | 2.90 |
| learned, decoder probs only | 0.811 | 0.3 | -2.26 | 27.5 | 0.46 | 54.6 | 27.1 | 9.8 | 8.1 | 0.78 |
| learned, probs + command (deployed) | 0.817 | 0.3 | -2.14 | 27.1 | 0.48 | 58.8 | 31.7 | 9.8 | 11.0 | 1.36 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.032 | [-0.133, +0.068] |  |
| learned - reduced | correct direction % | +9.381 | [-2.267, +21.698] |  |
| learned - reduced | direction precision | -0.069 | [-0.328, +0.205] |  |
| learned - reduced | moving during cue % | +17.001 | [+3.980, +29.388] | ✓ |
| learned - reduced | wrong direction % | +7.619 | [-7.171, +22.781] |  |
| learned - reduced | latency s | -0.731 | [-1.640, +0.078] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.267, +0.267] |  |
| learned - reduced | RMS jerk | -3.888 | [-14.826, +7.056] |  |
| learned - raw | tracking NRMSE | -0.065 | [-0.165, +0.033] |  |
| learned - raw | correct direction % | +8.002 | [-3.673, +20.011] |  |
| learned - raw | direction precision | -0.084 | [-0.320, +0.162] |  |
| learned - raw | moving during cue % | +11.956 | [-2.665, +26.023] |  |
| learned - raw | wrong direction % | +3.954 | [-11.984, +20.154] |  |
| learned - raw | latency s | -0.249 | [-1.167, +0.651] |  |
| learned - raw | false starts / trial | -0.233 | [-0.633, +0.100] |  |
| learned - raw | RMS jerk | -106.766 | [-129.557, -85.082] | ✓ |
| reduced - raw | tracking NRMSE | -0.033 | [-0.056, -0.011] | ✓ |
| reduced - raw | correct direction % | -1.379 | [-4.915, +2.730] |  |
| reduced - raw | direction precision | -0.005 | [-0.123, +0.106] |  |
| reduced - raw | moving during cue % | -5.045 | [-10.142, +0.661] |  |
| reduced - raw | wrong direction % | -3.666 | [-7.041, -0.367] | ✓ |
| reduced - raw | latency s | +0.467 | [+0.352, +0.589] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.533, +0.033] |  |
| reduced - raw | RMS jerk | -102.878 | [-125.676, -80.736] | ✓ |

One subject (S001), two held-out runs, simulation only.
