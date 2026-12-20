# Fair comparison and trial-level statistics - S002 (gazebo)

5 training and 6 test sessions (gazebo). Arm response fitted on the training logs: delay 0 ms, tau 20 ms (R² 0.987).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same gazebo training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 77.6 | -2.68 | 20.5 | 0.44 | 47.5 | 27.0 | 12.7 | 19.2 | 2.00 |
| Butterworth, Phase 5 params | 0.832 | 1.5 | -2.09 | 17.5 | 0.45 | 40.1 | 22.6 | 8.8 | 13.8 | 2.22 |
| Butterworth, re-tuned on the same sim logs | 0.856 | 1.3 | -2.04 | 15.4 | 0.42 | 38.1 | 22.7 | 7.8 | 13.8 | 2.50 |
| learned, command history only | 0.716 | 0.1 | -1.93 | 4.9 | 0.47 | 9.4 | 4.5 | 2.0 | 1.9 | 2.69 |
| learned, decoder probs only | 0.675 | 0.2 | -1.88 | 31.3 | 0.56 | 42.8 | 11.5 | 4.4 | 5.1 | 2.38 |
| learned, probs + command (deployed) | 0.679 | 0.2 | -1.95 | 33.8 | 0.67 | 44.0 | 10.2 | 3.9 | 6.1 | 2.06 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.192 | [-0.274, -0.108] | ✓ |
| learned - reduced | correct direction % | +12.026 | [-1.530, +26.363] |  |
| learned - reduced | direction precision | +0.260 | [-0.007, +0.519] |  |
| learned - reduced | moving during cue % | -3.664 | [-17.419, +10.371] |  |
| learned - reduced | wrong direction % | -15.690 | [-25.727, -5.679] | ✓ |
| learned - reduced | latency s | -0.009 | [-0.902, +0.753] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.467, +0.033] |  |
| learned - reduced | RMS jerk | -4.586 | [-14.638, +4.901] |  |
| learned - raw | tracking NRMSE | -0.213 | [-0.302, -0.122] | ✓ |
| learned - raw | correct direction % | +7.665 | [-6.784, +22.985] |  |
| learned - raw | direction precision | +0.229 | [-0.023, +0.476] |  |
| learned - raw | moving during cue % | -12.584 | [-26.901, +2.180] |  |
| learned - raw | wrong direction % | -20.249 | [-31.117, -9.666] | ✓ |
| learned - raw | latency s | +0.126 | [-1.032, +1.198] |  |
| learned - raw | false starts / trial | -0.267 | [-0.667, +0.100] |  |
| learned - raw | RMS jerk | -121.676 | [-143.418, -98.573] | ✓ |
| reduced - raw | tracking NRMSE | -0.021 | [-0.039, -0.004] | ✓ |
| reduced - raw | correct direction % | -4.361 | [-6.811, -2.151] | ✗ |
| reduced - raw | direction precision | -0.012 | [-0.052, +0.030] |  |
| reduced - raw | moving during cue % | -8.920 | [-12.391, -5.756] | ✗ |
| reduced - raw | wrong direction % | -4.559 | [-7.041, -2.254] | ✓ |
| reduced - raw | latency s | +0.481 | [+0.301, +0.749] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.400, +0.233] |  |
| reduced - raw | RMS jerk | -117.091 | [-138.557, -95.447] | ✓ |

One subject (S002), two held-out runs, simulation only.
