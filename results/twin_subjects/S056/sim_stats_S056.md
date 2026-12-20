# Fair comparison and trial-level statistics - S056 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 146.1 | -2.48 | 23.0 | 0.26 | 87.0 | 64.1 | 8.8 | 32.2 | 0.99 |
| Butterworth, Phase 5 params | 1.005 | 3.2 | -2.48 | 21.0 | 0.25 | 80.2 | 59.2 | 15.1 | 31.3 | 1.28 |
| Butterworth, re-tuned on the same sim logs | 0.989 | 1.9 | -2.39 | 20.2 | 0.25 | 77.1 | 57.0 | 11.2 | 23.5 | 1.07 |
| learned, command history only | 1.157 | 8.9 | -2.66 | 15.3 | 0.17 | 92.1 | 76.8 | 16.6 | 30.8 | 0.74 |
| learned, decoder probs only | 1.068 | 8.5 | -2.63 | 24.8 | 0.28 | 88.7 | 63.9 | 18.5 | 28.8 | 0.62 |
| learned, probs + command (deployed) | 1.036 | 9.0 | -2.75 | 22.6 | 0.28 | 80.7 | 58.1 | 22.4 | 31.5 | 0.52 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.008 | [-0.070, +0.052] |  |
| learned - reduced | correct direction % | +2.070 | [-5.117, +8.992] |  |
| learned - reduced | direction precision | +0.012 | [-0.084, +0.104] |  |
| learned - reduced | moving during cue % | +0.613 | [-9.714, +9.870] |  |
| learned - reduced | wrong direction % | -1.457 | [-11.692, +8.260] |  |
| learned - reduced | latency s | -0.530 | [-1.078, -0.078] | ✓ |
| learned - reduced | false starts / trial | +0.567 | [+0.233, +0.933] | ✗ |
| learned - reduced | RMS jerk | +10.855 | [+2.697, +19.115] | ✗ |
| learned - raw | tracking NRMSE | -0.057 | [-0.118, +0.004] |  |
| learned - raw | correct direction % | -2.462 | [-11.345, +5.771] |  |
| learned - raw | direction precision | -0.004 | [-0.102, +0.093] |  |
| learned - raw | moving during cue % | -15.376 | [-25.200, -6.592] | ✗ |
| learned - raw | wrong direction % | -12.914 | [-23.511, -2.956] | ✓ |
| learned - raw | latency s | -0.376 | [-0.949, +0.138] |  |
| learned - raw | false starts / trial | +1.100 | [+0.733, +1.467] | ✗ |
| learned - raw | RMS jerk | -106.859 | [-119.213, -94.750] | ✓ |
| reduced - raw | tracking NRMSE | -0.049 | [-0.071, -0.026] | ✓ |
| reduced - raw | correct direction % | -4.532 | [-7.351, -1.847] | ✗ |
| reduced - raw | direction precision | -0.016 | [-0.043, +0.013] |  |
| reduced - raw | moving during cue % | -15.989 | [-20.067, -12.187] | ✗ |
| reduced - raw | wrong direction % | -11.458 | [-15.853, -7.224] | ✓ |
| reduced - raw | latency s | +0.316 | [+0.210, +0.417] | ✗ |
| reduced - raw | false starts / trial | +0.533 | [+0.267, +0.800] | ✗ |
| reduced - raw | RMS jerk | -117.713 | [-130.663, -104.061] | ✓ |

One subject (S056), two held-out runs, simulation only.
