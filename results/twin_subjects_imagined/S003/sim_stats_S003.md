# Fair comparison and trial-level statistics - S003 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.097 | 180.7 | -2.85 | 24.1 | 0.28 | 78.7 | 54.6 | 8.9 | 37.9 | 0.00 |
| Butterworth, Phase 5 params | 1.054 | 3.0 | -2.67 | 23.6 | 0.29 | 74.7 | 51.1 | 21.9 | 21.9 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 1.037 | 1.8 | -2.60 | 23.0 | 0.29 | 72.2 | 49.2 | 23.3 | 21.9 | 0.26 |
| learned, command history only | 1.083 | 4.8 | -2.78 | 18.5 | 0.24 | 75.3 | 56.8 | 43.9 | 31.5 | 0.06 |
| learned, decoder probs only | 0.919 | 2.4 | -2.52 | 9.2 | 0.23 | 44.0 | 34.8 | 16.8 | 8.8 | 1.00 |
| learned, probs + command (deployed) | 0.914 | 3.0 | -2.44 | 10.4 | 0.26 | 45.4 | 35.0 | 19.1 | 12.6 | 1.04 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.100 | [-0.219, +0.016] |  |
| learned - reduced | correct direction % | -11.714 | [-24.305, -0.488] | ✗ |
| learned - reduced | direction precision | +0.010 | [-0.162, +0.184] |  |
| learned - reduced | moving during cue % | -27.184 | [-43.216, -10.679] | ✗ |
| learned - reduced | wrong direction % | -15.470 | [-30.026, -0.765] | ✓ |
| learned - reduced | latency s | +0.315 | [-0.920, +1.430] |  |
| learned - reduced | false starts / trial | +0.333 | [-0.033, +0.700] |  |
| learned - reduced | RMS jerk | -10.472 | [-19.365, -0.794] | ✓ |
| learned - raw | tracking NRMSE | -0.237 | [-0.315, -0.160] | ✓ |
| learned - raw | correct direction % | -14.943 | [-24.055, -6.575] | ✗ |
| learned - raw | direction precision | -0.025 | [-0.130, +0.079] |  |
| learned - raw | moving during cue % | -43.144 | [-56.056, -29.991] | ✗ |
| learned - raw | wrong direction % | -28.201 | [-39.934, -15.852] | ✓ |
| learned - raw | latency s | +0.123 | [-1.231, +1.440] |  |
| learned - raw | false starts / trial | +0.433 | [+0.067, +0.800] | ✗ |
| learned - raw | RMS jerk | -143.032 | [-162.867, -123.384] | ✓ |
| reduced - raw | tracking NRMSE | -0.137 | [-0.216, -0.061] | ✓ |
| reduced - raw | correct direction % | -3.229 | [-9.987, +3.437] |  |
| reduced - raw | direction precision | +0.017 | [-0.088, +0.121] |  |
| reduced - raw | moving during cue % | -15.960 | [-24.837, -7.623] | ✗ |
| reduced - raw | wrong direction % | -12.731 | [-21.809, -3.842] | ✓ |
| reduced - raw | latency s | +0.408 | [+0.012, +0.854] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.233, +0.433] |  |
| reduced - raw | RMS jerk | -132.560 | [-150.741, -114.389] | ✓ |

One subject (S003), two held-out runs, simulation only.
