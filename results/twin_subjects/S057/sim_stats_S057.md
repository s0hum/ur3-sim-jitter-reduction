# Fair comparison and trial-level statistics - S057 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.702 | 109.0 | -2.53 | 41.7 | 0.75 | 55.8 | 14.1 | 8.4 | 16.2 | 1.12 |
| Butterworth, Phase 5 params | 0.669 | 1.4 | -1.97 | 38.7 | 0.79 | 49.6 | 10.9 | 7.0 | 9.3 | 1.45 |
| Butterworth, re-tuned on the same sim logs | 0.661 | 0.8 | -1.90 | 37.1 | 0.80 | 46.6 | 9.5 | 5.6 | 8.3 | 1.58 |
| learned, command history only | 0.674 | 0.1 | -1.79 | 15.0 | 0.76 | 19.7 | 4.7 | 0.9 | 3.6 | 2.91 |
| learned, decoder probs only | 0.646 | 0.2 | -1.86 | 22.1 | 0.83 | 25.1 | 3.1 | 1.9 | 3.1 | 2.51 |
| learned, probs + command (deployed) | 0.679 | 0.2 | -1.76 | 22.5 | 0.68 | 30.7 | 8.3 | 2.3 | 5.0 | 2.08 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.013 | [-0.043, +0.070] |  |
| learned - reduced | correct direction % | -12.813 | [-22.580, -4.032] | ✗ |
| learned - reduced | direction precision | -0.145 | [-0.290, -0.012] | ✗ |
| learned - reduced | moving during cue % | -13.221 | [-22.942, -3.779] | ✗ |
| learned - reduced | wrong direction % | -0.408 | [-7.259, +5.460] |  |
| learned - reduced | latency s | +0.347 | [+0.052, +0.606] | ✗ |
| learned - reduced | false starts / trial | -0.133 | [-0.300, +0.033] |  |
| learned - reduced | RMS jerk | -11.196 | [-19.092, -3.369] | ✓ |
| learned - raw | tracking NRMSE | -0.016 | [-0.077, +0.042] |  |
| learned - raw | correct direction % | -18.822 | [-28.515, -9.809] | ✗ |
| learned - raw | direction precision | -0.021 | [-0.171, +0.128] |  |
| learned - raw | moving during cue % | -25.469 | [-35.005, -16.418] | ✗ |
| learned - raw | wrong direction % | -6.647 | [-13.685, -0.680] | ✓ |
| learned - raw | latency s | +0.862 | [+0.566, +1.131] | ✗ |
| learned - raw | false starts / trial | -0.500 | [-0.733, -0.300] | ✓ |
| learned - raw | RMS jerk | -89.905 | [-103.528, -77.544] | ✓ |
| reduced - raw | tracking NRMSE | -0.029 | [-0.054, -0.004] | ✓ |
| reduced - raw | correct direction % | -6.010 | [-8.748, -3.240] | ✗ |
| reduced - raw | direction precision | +0.062 | [+0.014, +0.115] | ✓ |
| reduced - raw | moving during cue % | -12.248 | [-15.905, -8.536] | ✗ |
| reduced - raw | wrong direction % | -6.239 | [-8.961, -3.694] | ✓ |
| reduced - raw | latency s | +0.498 | [+0.433, +0.554] | ✗ |
| reduced - raw | false starts / trial | -0.367 | [-0.600, -0.167] | ✓ |
| reduced - raw | RMS jerk | -78.709 | [-91.274, -67.197] | ✓ |

One subject (S057), two held-out runs, simulation only.
