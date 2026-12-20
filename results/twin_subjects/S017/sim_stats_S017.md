# Fair comparison and trial-level statistics - S017 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.898 | 117.4 | -3.11 | 20.4 | 0.40 | 48.0 | 27.7 | 6.8 | 21.8 | 1.94 |
| Butterworth, Phase 5 params | 0.867 | 1.5 | -2.12 | 16.7 | 0.42 | 38.4 | 21.7 | 6.8 | 11.9 | 2.37 |
| Butterworth, re-tuned on the same sim logs | 0.878 | 2.6 | -2.29 | 17.1 | 0.40 | 41.0 | 24.0 | 11.7 | 21.3 | 2.26 |
| learned, command history only | 0.800 | 0.4 | -1.89 | 12.2 | 0.49 | 23.0 | 10.8 | 8.8 | 7.5 | 2.61 |
| learned, decoder probs only | 0.911 | 0.4 | -1.95 | 31.7 | 0.46 | 68.3 | 36.6 | 8.3 | 11.6 | 1.61 |
| learned, probs + command (deployed) | 0.942 | 0.5 | -2.05 | 29.7 | 0.42 | 71.5 | 41.8 | 10.7 | 14.8 | 1.35 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.048 | [-0.070, +0.159] |  |
| learned - reduced | correct direction % | +5.333 | [-4.740, +16.240] |  |
| learned - reduced | direction precision | -0.138 | [-0.337, +0.061] |  |
| learned - reduced | moving during cue % | +25.706 | [+14.619, +36.236] | ✓ |
| learned - reduced | wrong direction % | +20.374 | [+6.220, +34.340] | ✗ |
| learned - reduced | latency s | +0.231 | [-0.253, +0.613] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.167, +0.400] |  |
| learned - reduced | RMS jerk | -3.551 | [-12.200, +5.067] |  |
| learned - raw | tracking NRMSE | +0.018 | [-0.103, +0.135] |  |
| learned - raw | correct direction % | +1.292 | [-9.880, +13.072] |  |
| learned - raw | direction precision | -0.114 | [-0.301, +0.073] |  |
| learned - raw | moving during cue % | +15.497 | [+3.730, +26.895] | ✓ |
| learned - raw | wrong direction % | +14.205 | [-0.128, +28.326] |  |
| learned - raw | latency s | +0.645 | [+0.240, +0.993] | ✗ |
| learned - raw | false starts / trial | +0.133 | [-0.133, +0.400] |  |
| learned - raw | RMS jerk | -93.097 | [-109.198, -78.267] | ✓ |
| reduced - raw | tracking NRMSE | -0.030 | [-0.045, -0.016] | ✓ |
| reduced - raw | correct direction % | -4.040 | [-5.928, -2.204] | ✗ |
| reduced - raw | direction precision | +0.010 | [-0.023, +0.044] |  |
| reduced - raw | moving during cue % | -10.209 | [-12.766, -7.744] | ✗ |
| reduced - raw | wrong direction % | -6.169 | [-8.343, -4.112] | ✓ |
| reduced - raw | latency s | +0.415 | [+0.313, +0.555] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.233, +0.267] |  |
| reduced - raw | RMS jerk | -89.546 | [-104.618, -76.377] | ✓ |

One subject (S017), two held-out runs, simulation only.
