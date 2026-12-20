# Fair comparison and trial-level statistics - S023 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.868 | 122.7 | -2.63 | 16.2 | 0.34 | 48.1 | 31.9 | 5.4 | 20.8 | 2.44 |
| Butterworth, Phase 5 params | 0.828 | 1.6 | -1.95 | 13.3 | 0.34 | 39.1 | 25.8 | 8.3 | 12.1 | 2.32 |
| Butterworth, re-tuned on the same sim logs | 0.852 | 1.3 | -1.90 | 12.6 | 0.34 | 37.2 | 24.6 | 7.3 | 11.9 | 2.60 |
| learned, command history only | 0.811 | 0.3 | -1.96 | 4.5 | 0.22 | 20.7 | 16.2 | 5.9 | 4.8 | 2.62 |
| learned, decoder probs only | 0.771 | 0.3 | -1.70 | 9.2 | 0.37 | 26.0 | 16.8 | 3.9 | 6.8 | 2.70 |
| learned, probs + command (deployed) | 0.801 | 0.3 | -1.97 | 8.8 | 0.32 | 29.2 | 20.4 | 4.4 | 6.3 | 2.05 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.047 | [-0.110, +0.004] |  |
| learned - reduced | correct direction % | -3.819 | [-7.739, +0.638] |  |
| learned - reduced | direction precision | -0.168 | [-0.332, -0.023] | ✗ |
| learned - reduced | moving during cue % | -6.580 | [-14.042, +0.572] |  |
| learned - reduced | wrong direction % | -2.761 | [-10.759, +5.070] |  |
| learned - reduced | latency s | -0.466 | [-1.209, +0.217] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.333, +0.067] |  |
| learned - reduced | RMS jerk | -4.219 | [-10.011, +0.904] |  |
| learned - raw | tracking NRMSE | -0.070 | [-0.125, -0.020] | ✓ |
| learned - raw | correct direction % | -7.578 | [-12.132, -2.779] | ✗ |
| learned - raw | direction precision | -0.113 | [-0.241, -0.000] | ✗ |
| learned - raw | moving during cue % | -19.678 | [-28.135, -10.937] | ✗ |
| learned - raw | wrong direction % | -12.100 | [-20.241, -3.569] | ✓ |
| learned - raw | latency s | +0.194 | [-0.514, +0.806] |  |
| learned - raw | false starts / trial | +0.000 | [-0.233, +0.233] |  |
| learned - raw | RMS jerk | -102.454 | [-116.628, -88.233] | ✓ |
| reduced - raw | tracking NRMSE | -0.023 | [-0.044, -0.001] | ✓ |
| reduced - raw | correct direction % | -3.759 | [-6.249, -1.547] | ✗ |
| reduced - raw | direction precision | +0.070 | [+0.006, +0.139] | ✓ |
| reduced - raw | moving during cue % | -13.099 | [-16.266, -9.640] | ✗ |
| reduced - raw | wrong direction % | -9.339 | [-12.494, -6.112] | ✓ |
| reduced - raw | latency s | +0.773 | [+0.588, +1.035] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.100, +0.400] |  |
| reduced - raw | RMS jerk | -98.235 | [-113.025, -83.397] | ✓ |

One subject (S023), two held-out runs, simulation only.
