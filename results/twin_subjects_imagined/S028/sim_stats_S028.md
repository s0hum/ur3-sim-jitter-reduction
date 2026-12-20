# Fair comparison and trial-level statistics - S028 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.954 | 132.1 | -3.13 | 18.5 | 0.36 | 47.8 | 29.3 | 16.6 | 23.5 | 1.00 |
| Butterworth, Phase 5 params | 0.900 | 1.7 | -2.90 | 15.9 | 0.34 | 41.2 | 25.3 | 15.1 | 14.1 | 1.61 |
| Butterworth, re-tuned on the same sim logs | 0.915 | 0.8 | -2.32 | 13.8 | 0.31 | 41.1 | 27.2 | 14.6 | 13.8 | 1.57 |
| learned, command history only | 0.832 | 0.4 | -1.97 | 11.3 | 0.37 | 27.1 | 15.7 | 8.3 | 5.8 | 1.44 |
| learned, decoder probs only | 0.846 | 0.2 | -1.86 | 13.7 | 0.27 | 30.6 | 16.9 | 3.9 | 3.4 | 0.40 |
| learned, probs + command (deployed) | 0.827 | 0.3 | -2.03 | 14.8 | 0.32 | 30.3 | 15.5 | 6.3 | 4.6 | 2.11 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.162 | [-0.253, -0.070] | ✓ |
| learned - reduced | correct direction % | +1.657 | [-9.586, +13.007] |  |
| learned - reduced | direction precision | +0.232 | [-0.047, +0.538] |  |
| learned - reduced | moving during cue % | -13.646 | [-27.843, +1.154] |  |
| learned - reduced | wrong direction % | -15.303 | [-24.163, -5.855] | ✓ |
| learned - reduced | latency s | +0.273 | [-1.220, +2.780] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.233, +0.233] |  |
| learned - reduced | RMS jerk | -7.589 | [-15.348, -0.044] | ✓ |
| learned - raw | tracking NRMSE | -0.190 | [-0.283, -0.095] | ✓ |
| learned - raw | correct direction % | -6.897 | [-17.956, +4.699] |  |
| learned - raw | direction precision | +0.033 | [-0.151, +0.263] |  |
| learned - raw | moving during cue % | -27.759 | [-42.924, -11.769] | ✗ |
| learned - raw | wrong direction % | -20.861 | [-30.751, -10.752] | ✓ |
| learned - raw | latency s | +0.527 | [-0.620, +2.017] |  |
| learned - raw | false starts / trial | -0.700 | [-1.100, -0.333] | ✓ |
| learned - raw | RMS jerk | -110.177 | [-123.982, -95.858] | ✓ |
| reduced - raw | tracking NRMSE | -0.029 | [-0.076, +0.024] |  |
| reduced - raw | correct direction % | -8.554 | [-12.842, -4.687] | ✗ |
| reduced - raw | direction precision | -0.083 | [-0.165, -0.003] | ✗ |
| reduced - raw | moving during cue % | -14.112 | [-19.808, -8.542] | ✗ |
| reduced - raw | wrong direction % | -5.559 | [-11.231, +0.233] |  |
| reduced - raw | latency s | +1.040 | [+0.770, +1.295] | ✗ |
| reduced - raw | false starts / trial | -0.700 | [-1.133, -0.300] | ✓ |
| reduced - raw | RMS jerk | -102.588 | [-116.862, -86.251] | ✓ |

One subject (S028), two held-out runs, simulation only.
