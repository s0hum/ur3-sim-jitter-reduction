# Fair comparison and trial-level statistics - S046 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.755 | 91.1 | -2.71 | 26.1 | 0.66 | 38.9 | 12.8 | 8.9 | 10.0 | 1.51 |
| Butterworth, Phase 5 params | 0.742 | 1.2 | -2.10 | 23.2 | 0.64 | 35.9 | 12.7 | 8.4 | 8.3 | 1.83 |
| Butterworth, re-tuned on the same sim logs | 0.738 | 0.7 | -1.97 | 22.0 | 0.63 | 34.4 | 12.4 | 7.0 | 7.6 | 1.96 |
| learned, command history only | 0.698 | 0.2 | -1.91 | 10.5 | 0.56 | 14.7 | 4.2 | 1.9 | 2.6 | 2.76 |
| learned, decoder probs only | 0.703 | 0.2 | -1.97 | 36.6 | 0.71 | 51.5 | 14.9 | 4.7 | 7.9 | 2.13 |
| learned, probs + command (deployed) | 0.720 | 0.2 | -1.98 | 36.2 | 0.71 | 52.1 | 15.9 | 5.6 | 9.3 | 2.22 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.054 | [-0.113, +0.010] |  |
| learned - reduced | correct direction % | +6.856 | [-2.245, +15.945] |  |
| learned - reduced | direction precision | -0.008 | [-0.187, +0.177] |  |
| learned - reduced | moving during cue % | +7.804 | [-3.333, +18.248] |  |
| learned - reduced | wrong direction % | +0.948 | [-6.634, +8.915] |  |
| learned - reduced | latency s | -0.199 | [-0.600, +0.171] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.433, +0.000] |  |
| learned - reduced | RMS jerk | -7.784 | [-17.101, +1.777] |  |
| learned - raw | tracking NRMSE | -0.061 | [-0.125, +0.005] |  |
| learned - raw | correct direction % | +2.085 | [-7.149, +11.378] |  |
| learned - raw | direction precision | -0.083 | [-0.262, +0.095] |  |
| learned - raw | moving during cue % | +2.801 | [-8.982, +14.014] |  |
| learned - raw | wrong direction % | +0.716 | [-7.261, +8.914] |  |
| learned - raw | latency s | +0.165 | [-0.217, +0.526] |  |
| learned - raw | false starts / trial | -0.300 | [-0.567, -0.033] | ✓ |
| learned - raw | RMS jerk | -64.176 | [-78.566, -48.530] | ✓ |
| reduced - raw | tracking NRMSE | -0.007 | [-0.031, +0.017] |  |
| reduced - raw | correct direction % | -4.771 | [-7.327, -2.527] | ✗ |
| reduced - raw | direction precision | -0.030 | [-0.079, +0.016] |  |
| reduced - raw | moving during cue % | -5.004 | [-7.691, -2.417] | ✗ |
| reduced - raw | wrong direction % | -0.232 | [-1.878, +1.254] |  |
| reduced - raw | latency s | +0.386 | [+0.319, +0.455] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.233, +0.100] |  |
| reduced - raw | RMS jerk | -56.392 | [-71.024, -41.662] | ✓ |

One subject (S046), two held-out runs, simulation only.
