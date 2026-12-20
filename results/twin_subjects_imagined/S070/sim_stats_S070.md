# Fair comparison and trial-level statistics - S070 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 125.0 | -3.29 | 38.1 | 0.58 | 66.2 | 28.2 | 12.7 | 25.2 | 1.31 |
| Butterworth, Phase 5 params | 0.832 | 1.6 | -2.36 | 35.7 | 0.57 | 63.2 | 27.4 | 9.8 | 19.1 | 1.62 |
| Butterworth, re-tuned on the same sim logs | 0.824 | 0.9 | -2.20 | 34.6 | 0.57 | 61.2 | 26.6 | 8.8 | 18.7 | 1.73 |
| learned, command history only | 0.923 | 8.5 | -2.48 | 39.5 | 0.48 | 80.2 | 40.6 | 16.6 | 32.7 | 1.39 |
| learned, decoder probs only | 0.961 | 7.9 | -2.50 | 41.7 | 0.45 | 93.1 | 51.5 | 17.1 | 28.1 | 0.78 |
| learned, probs + command (deployed) | 0.937 | 8.4 | -2.53 | 41.2 | 0.45 | 90.9 | 49.7 | 18.0 | 28.4 | 1.12 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.056 | [-0.057, +0.171] |  |
| learned - reduced | correct direction % | +4.680 | [-8.779, +18.715] |  |
| learned - reduced | direction precision | -0.147 | [-0.335, +0.038] |  |
| learned - reduced | moving during cue % | +18.778 | [+7.212, +30.476] | ✓ |
| learned - reduced | wrong direction % | +14.098 | [-1.534, +29.779] |  |
| learned - reduced | latency s | -0.855 | [-1.515, -0.163] | ✓ |
| learned - reduced | false starts / trial | +0.667 | [+0.233, +1.200] | ✗ |
| learned - reduced | RMS jerk | +6.055 | [-3.909, +15.945] |  |
| learned - raw | tracking NRMSE | +0.036 | [-0.071, +0.146] |  |
| learned - raw | correct direction % | -2.488 | [-15.024, +10.402] |  |
| learned - raw | direction precision | -0.125 | [-0.272, +0.024] |  |
| learned - raw | moving during cue % | +7.888 | [-3.403, +19.665] |  |
| learned - raw | wrong direction % | +10.375 | [-3.966, +24.977] |  |
| learned - raw | latency s | -0.345 | [-0.905, +0.207] |  |
| learned - raw | false starts / trial | +0.400 | [-0.133, +0.967] |  |
| learned - raw | RMS jerk | -90.821 | [-104.158, -77.302] | ✓ |
| reduced - raw | tracking NRMSE | -0.020 | [-0.049, +0.011] |  |
| reduced - raw | correct direction % | -7.168 | [-12.023, -2.129] | ✗ |
| reduced - raw | direction precision | +0.026 | [-0.040, +0.096] |  |
| reduced - raw | moving during cue % | -10.890 | [-16.050, -5.735] | ✗ |
| reduced - raw | wrong direction % | -3.722 | [-8.009, +0.275] |  |
| reduced - raw | latency s | +0.629 | [+0.399, +0.930] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.533, -0.033] | ✓ |
| reduced - raw | RMS jerk | -96.876 | [-112.341, -81.058] | ✓ |

One subject (S070), two held-out runs, simulation only.
