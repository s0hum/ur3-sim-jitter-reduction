# Fair comparison and trial-level statistics - S087 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 151.5 | -2.97 | 22.4 | 0.33 | 67.2 | 44.9 | 9.3 | 31.8 | 0.57 |
| Butterworth, Phase 5 params | 0.962 | 0.5 | -2.36 | 18.6 | 0.29 | 60.5 | 41.8 | 10.7 | 16.5 | 1.12 |
| Butterworth, re-tuned on the same sim logs | 0.962 | 0.5 | -2.36 | 18.6 | 0.29 | 60.5 | 41.8 | 10.7 | 16.5 | 1.12 |
| learned, command history only | 0.714 | 1.4 | -1.49 | 0.7 | 0.50 | 1.2 | 0.5 | 1.0 | 0.0 | 1.22 |
| learned, decoder probs only | 0.821 | 3.3 | -2.00 | 0.7 | 0.05 | 12.1 | 11.4 | 5.9 | 3.4 | 0.00 |
| learned, probs + command (deployed) | 0.840 | 5.8 | -2.18 | 4.8 | 0.21 | 22.5 | 17.7 | 14.1 | 10.2 | 1.42 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.015 | [-0.132, +0.110] |  |
| learned - reduced | correct direction % | -18.032 | [-30.617, -6.919] | ✗ |
| learned - reduced | direction precision | -0.427 | [-0.631, -0.226] | ✗ |
| learned - reduced | moving during cue % | -22.777 | [-38.551, -6.358] | ✗ |
| learned - reduced | wrong direction % | -4.745 | [-21.170, +11.636] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.600 | [+0.200, +1.033] | ✗ |
| learned - reduced | RMS jerk | -15.341 | [-22.309, -8.421] | ✓ |
| learned - raw | tracking NRMSE | -0.183 | [-0.272, -0.087] | ✓ |
| learned - raw | correct direction % | -20.642 | [-30.363, -11.523] | ✗ |
| learned - raw | direction precision | -0.255 | [-0.434, -0.076] | ✗ |
| learned - raw | moving during cue % | -43.572 | [-59.447, -26.922] | ✗ |
| learned - raw | wrong direction % | -22.931 | [-38.856, -6.332] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.400 | [+0.000, +0.800] |  |
| learned - raw | RMS jerk | -129.332 | [-147.091, -112.659] | ✓ |
| reduced - raw | tracking NRMSE | -0.168 | [-0.272, -0.071] | ✓ |
| reduced - raw | correct direction % | -2.609 | [-15.935, +11.976] |  |
| reduced - raw | direction precision | +0.032 | [-0.162, +0.244] |  |
| reduced - raw | moving during cue % | -20.795 | [-36.031, -5.509] | ✗ |
| reduced - raw | wrong direction % | -18.186 | [-32.295, -4.885] | ✓ |
| reduced - raw | latency s | +1.532 | [+0.220, +2.708] | ✗ |
| reduced - raw | false starts / trial | -0.200 | [-0.567, +0.167] |  |
| reduced - raw | RMS jerk | -113.991 | [-130.441, -97.958] | ✓ |

One subject (S087), two held-out runs, simulation only.
