# Fair comparison and trial-level statistics - S044 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.998 | 135.7 | -3.12 | 30.1 | 0.45 | 68.5 | 38.4 | 12.7 | 26.2 | 0.94 |
| Butterworth, Phase 5 params | 0.956 | 1.8 | -2.43 | 27.6 | 0.45 | 63.1 | 35.4 | 15.6 | 17.7 | 1.04 |
| Butterworth, re-tuned on the same sim logs | 0.942 | 1.1 | -2.25 | 26.6 | 0.44 | 61.3 | 34.7 | 14.6 | 17.2 | 1.19 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.822 | 4.5 | -2.12 | 11.3 | 0.39 | 28.6 | 17.3 | 5.4 | 7.5 | 1.07 |
| learned, probs + command (deployed) | 0.816 | 5.9 | -2.46 | 16.0 | 0.42 | 36.0 | 20.0 | 9.3 | 11.6 | 1.79 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.139 | [-0.234, -0.045] | ✓ |
| learned - reduced | correct direction % | -13.471 | [-25.453, -1.844] | ✗ |
| learned - reduced | direction precision | -0.187 | [-0.420, +0.035] |  |
| learned - reduced | moving during cue % | -30.900 | [-45.700, -15.403] | ✗ |
| learned - reduced | wrong direction % | -17.429 | [-31.043, -4.738] | ✓ |
| learned - reduced | latency s | +0.723 | [-0.126, +1.663] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.667, +0.067] |  |
| learned - reduced | RMS jerk | -11.598 | [-19.495, -3.653] | ✓ |
| learned - raw | tracking NRMSE | -0.182 | [-0.275, -0.091] | ✓ |
| learned - raw | correct direction % | -17.746 | [-29.786, -5.601] | ✗ |
| learned - raw | direction precision | -0.163 | [-0.380, +0.061] |  |
| learned - raw | moving during cue % | -40.707 | [-56.141, -24.856] | ✗ |
| learned - raw | wrong direction % | -22.961 | [-35.492, -10.832] | ✓ |
| learned - raw | latency s | +0.657 | [-0.090, +1.357] |  |
| learned - raw | false starts / trial | -0.267 | [-0.600, +0.100] |  |
| learned - raw | RMS jerk | -109.756 | [-123.994, -95.920] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.091, +0.006] |  |
| reduced - raw | correct direction % | -4.275 | [-7.867, -0.440] | ✗ |
| reduced - raw | direction precision | +0.021 | [-0.048, +0.091] |  |
| reduced - raw | moving during cue % | -9.808 | [-14.465, -5.168] | ✗ |
| reduced - raw | wrong direction % | -5.532 | [-10.843, -0.394] | ✓ |
| reduced - raw | latency s | +0.281 | [-0.132, +0.624] |  |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.333] |  |
| reduced - raw | RMS jerk | -98.158 | [-112.174, -83.946] | ✓ |

One subject (S044), two held-out runs, simulation only.
