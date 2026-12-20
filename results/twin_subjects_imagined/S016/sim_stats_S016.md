# Fair comparison and trial-level statistics - S016 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.005 | 153.8 | -2.70 | 19.9 | 0.29 | 69.0 | 49.1 | 12.7 | 33.0 | 1.50 |
| Butterworth, Phase 5 params | 0.890 | 0.5 | -2.25 | 13.1 | 0.28 | 47.4 | 34.3 | 13.7 | 15.5 | 1.94 |
| Butterworth, re-tuned on the same sim logs | 0.913 | 0.5 | -2.20 | 12.4 | 0.25 | 50.5 | 38.1 | 12.7 | 16.0 | 2.43 |
| learned, command history only | 0.712 | 0.1 | -1.77 | 1.2 | 0.50 | 3.8 | 2.6 | 0.0 | 0.2 | 1.28 |
| learned, decoder probs only | 0.791 | 0.3 | -1.95 | 16.6 | 0.53 | 31.1 | 14.5 | 5.4 | 6.3 | 1.84 |
| learned, probs + command (deployed) | 0.824 | 0.4 | -1.95 | 16.3 | 0.51 | 32.0 | 15.7 | 10.7 | 7.8 | 1.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.115 | [-0.203, -0.030] | ✓ |
| learned - reduced | correct direction % | +1.191 | [-10.501, +12.033] |  |
| learned - reduced | direction precision | +0.022 | [-0.337, +0.383] |  |
| learned - reduced | moving during cue % | -25.491 | [-39.165, -11.471] | ✗ |
| learned - reduced | wrong direction % | -26.682 | [-41.175, -12.620] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.200 | [-0.067, +0.433] |  |
| learned - reduced | RMS jerk | -7.732 | [-14.784, -0.812] | ✓ |
| learned - raw | tracking NRMSE | -0.197 | [-0.269, -0.123] | ✓ |
| learned - raw | correct direction % | -9.280 | [-20.558, +2.070] |  |
| learned - raw | direction precision | -0.046 | [-0.272, +0.194] |  |
| learned - raw | moving during cue % | -46.336 | [-59.004, -31.437] | ✗ |
| learned - raw | wrong direction % | -37.056 | [-49.163, -24.942] | ✓ |
| learned - raw | latency s | +0.164 | [-1.164, +1.664] |  |
| learned - raw | false starts / trial | -0.200 | [-0.467, +0.067] |  |
| learned - raw | RMS jerk | -133.695 | [-148.155, -118.137] | ✓ |
| reduced - raw | tracking NRMSE | -0.082 | [-0.145, -0.020] | ✓ |
| reduced - raw | correct direction % | -10.471 | [-17.480, -3.771] | ✗ |
| reduced - raw | direction precision | -0.070 | [-0.204, +0.078] |  |
| reduced - raw | moving during cue % | -20.845 | [-33.187, -8.145] | ✗ |
| reduced - raw | wrong direction % | -10.374 | [-22.983, +2.306] |  |
| reduced - raw | latency s | +0.583 | [-0.932, +1.857] |  |
| reduced - raw | false starts / trial | -0.400 | [-0.733, -0.033] | ✓ |
| reduced - raw | RMS jerk | -125.962 | [-142.163, -108.341] | ✓ |

One subject (S016), two held-out runs, simulation only.
