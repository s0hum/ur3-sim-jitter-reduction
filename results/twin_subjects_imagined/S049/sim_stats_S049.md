# Fair comparison and trial-level statistics - S049 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.813 | 100.9 | -2.54 | 14.8 | 0.39 | 31.8 | 16.9 | 4.4 | 13.3 | 2.01 |
| Butterworth, Phase 5 params | 0.786 | 1.3 | -2.03 | 13.2 | 0.41 | 26.5 | 13.3 | 5.9 | 9.7 | 2.26 |
| Butterworth, re-tuned on the same sim logs | 0.778 | 0.8 | -1.97 | 12.5 | 0.42 | 24.6 | 12.0 | 6.3 | 8.2 | 2.40 |
| learned, command history only | 0.728 | 0.2 | -2.29 | 3.6 | 0.44 | 8.8 | 5.1 | 3.4 | 0.7 | 2.40 |
| learned, decoder probs only | 0.779 | 0.3 | -2.04 | 18.3 | 0.44 | 45.2 | 26.9 | 4.9 | 6.1 | 1.76 |
| learned, probs + command (deployed) | 0.787 | 0.3 | -2.00 | 17.1 | 0.42 | 45.8 | 28.7 | 6.3 | 5.1 | 1.68 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.038 | [-0.105, +0.021] |  |
| learned - reduced | correct direction % | +5.459 | [-2.699, +15.222] |  |
| learned - reduced | direction precision | +0.010 | [-0.178, +0.200] |  |
| learned - reduced | moving during cue % | +12.371 | [-2.740, +26.687] |  |
| learned - reduced | wrong direction % | +6.912 | [-4.936, +18.345] |  |
| learned - reduced | latency s | +0.589 | [-0.002, +1.260] |  |
| learned - reduced | false starts / trial | -0.167 | [-0.500, +0.133] |  |
| learned - reduced | RMS jerk | -7.118 | [-15.873, +1.451] |  |
| learned - raw | tracking NRMSE | -0.064 | [-0.131, -0.004] | ✓ |
| learned - raw | correct direction % | +1.739 | [-5.950, +10.734] |  |
| learned - raw | direction precision | -0.010 | [-0.183, +0.150] |  |
| learned - raw | moving during cue % | +3.096 | [-12.366, +17.370] |  |
| learned - raw | wrong direction % | +1.357 | [-10.769, +13.179] |  |
| learned - raw | latency s | +0.650 | [-0.162, +1.444] |  |
| learned - raw | false starts / trial | -0.033 | [-0.300, +0.200] |  |
| learned - raw | RMS jerk | -68.122 | [-90.384, -46.108] | ✓ |
| reduced - raw | tracking NRMSE | -0.026 | [-0.045, -0.007] | ✓ |
| reduced - raw | correct direction % | -3.720 | [-5.903, -1.919] | ✗ |
| reduced - raw | direction precision | -0.024 | [-0.073, +0.024] |  |
| reduced - raw | moving during cue % | -9.275 | [-14.512, -4.517] | ✗ |
| reduced - raw | wrong direction % | -5.555 | [-9.981, -1.622] | ✓ |
| reduced - raw | latency s | +0.371 | [+0.347, +0.401] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.067, +0.333] |  |
| reduced - raw | RMS jerk | -61.004 | [-81.236, -41.865] | ✓ |

One subject (S049), two held-out runs, simulation only.
