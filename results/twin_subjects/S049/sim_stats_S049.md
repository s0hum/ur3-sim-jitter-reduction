# Fair comparison and trial-level statistics - S049 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.762 | 106.6 | -2.68 | 39.6 | 0.70 | 57.3 | 17.7 | 3.4 | 16.0 | 1.87 |
| Butterworth, Phase 5 params | 0.745 | 1.4 | -2.09 | 35.1 | 0.72 | 48.7 | 13.6 | 5.4 | 11.6 | 2.20 |
| Butterworth, re-tuned on the same sim logs | 0.745 | 1.4 | -2.09 | 35.1 | 0.72 | 48.7 | 13.6 | 5.4 | 11.6 | 2.20 |
| learned, command history only | 0.743 | 0.3 | -1.76 | 26.4 | 0.78 | 33.6 | 7.2 | 3.9 | 8.2 | 2.76 |
| learned, decoder probs only | 0.693 | 0.3 | -1.69 | 31.2 | 0.83 | 37.4 | 6.2 | 1.0 | 6.3 | 2.41 |
| learned, probs + command (deployed) | 0.696 | 0.3 | -1.72 | 32.3 | 0.87 | 36.9 | 4.6 | 1.5 | 6.8 | 2.63 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.057 | [-0.105, -0.014] | ✓ |
| learned - reduced | correct direction % | -1.591 | [-5.221, +2.640] |  |
| learned - reduced | direction precision | +0.111 | [+0.012, +0.227] | ✓ |
| learned - reduced | moving during cue % | -9.700 | [-13.705, -5.285] | ✗ |
| learned - reduced | wrong direction % | -8.109 | [-14.221, -2.894] | ✓ |
| learned - reduced | latency s | +0.323 | [+0.219, +0.414] | ✗ |
| learned - reduced | false starts / trial | -0.267 | [-0.467, -0.067] | ✓ |
| learned - reduced | RMS jerk | -3.869 | [-7.714, -0.960] | ✓ |
| learned - raw | tracking NRMSE | -0.060 | [-0.120, -0.005] | ✓ |
| learned - raw | correct direction % | -7.224 | [-12.222, -1.801] | ✗ |
| learned - raw | direction precision | +0.157 | [+0.056, +0.272] | ✓ |
| learned - raw | moving during cue % | -20.652 | [-26.053, -15.125] | ✗ |
| learned - raw | wrong direction % | -13.429 | [-21.219, -6.530] | ✓ |
| learned - raw | latency s | +0.725 | [+0.608, +0.837] | ✗ |
| learned - raw | false starts / trial | -0.100 | [-0.267, +0.067] |  |
| learned - raw | RMS jerk | -95.713 | [-105.508, -86.019] | ✓ |
| reduced - raw | tracking NRMSE | -0.004 | [-0.021, +0.013] |  |
| reduced - raw | correct direction % | -5.633 | [-7.725, -3.544] | ✗ |
| reduced - raw | direction precision | +0.046 | [+0.008, +0.090] | ✓ |
| reduced - raw | moving during cue % | -10.953 | [-13.189, -8.883] | ✗ |
| reduced - raw | wrong direction % | -5.320 | [-8.120, -2.854] | ✓ |
| reduced - raw | latency s | +0.325 | [+0.155, +0.435] | ✗ |
| reduced - raw | false starts / trial | +0.167 | [-0.067, +0.400] |  |
| reduced - raw | RMS jerk | -91.844 | [-102.367, -81.547] | ✓ |

One subject (S049), two held-out runs, simulation only.
