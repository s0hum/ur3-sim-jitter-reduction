# Fair comparison and trial-level statistics - S105 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 133.8 | -2.57 | 16.0 | 0.28 | 58.4 | 42.5 | 8.3 | 27.9 | 1.87 |
| Butterworth, Phase 5 params | 0.967 | 1.7 | -2.26 | 12.8 | 0.26 | 51.7 | 38.8 | 12.2 | 15.5 | 2.07 |
| Butterworth, re-tuned on the same sim logs | 0.951 | 1.0 | -2.15 | 12.4 | 0.26 | 49.9 | 37.5 | 12.2 | 14.8 | 1.91 |
| learned, command history only | 0.991 | 9.7 | -2.52 | 19.1 | 0.32 | 61.7 | 42.5 | 23.4 | 38.8 | 1.25 |
| learned, decoder probs only | 0.789 | 3.8 | -1.93 | 5.9 | 0.38 | 26.0 | 20.1 | 3.9 | 1.9 | 1.03 |
| learned, probs + command (deployed) | 0.833 | 5.1 | -2.40 | 8.5 | 0.27 | 37.2 | 28.7 | 7.3 | 7.8 | 2.21 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.169 | [-0.264, -0.080] | ✓ |
| learned - reduced | correct direction % | -4.068 | [-11.057, +2.637] |  |
| learned - reduced | direction precision | +0.017 | [-0.293, +0.322] |  |
| learned - reduced | moving during cue % | -22.108 | [-35.194, -9.447] | ✗ |
| learned - reduced | wrong direction % | -18.040 | [-30.568, -6.306] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.267 | [-0.633, +0.100] |  |
| learned - reduced | RMS jerk | -7.947 | [-14.989, -0.833] | ✓ |
| learned - raw | tracking NRMSE | -0.229 | [-0.320, -0.140] | ✓ |
| learned - raw | correct direction % | -12.292 | [-21.278, -3.851] | ✗ |
| learned - raw | direction precision | -0.088 | [-0.353, +0.170] |  |
| learned - raw | moving during cue % | -43.249 | [-55.623, -30.779] | ✗ |
| learned - raw | wrong direction % | -30.957 | [-43.895, -18.241] | ✓ |
| learned - raw | latency s | +1.610 | [+0.110, +2.550] | ✗ |
| learned - raw | false starts / trial | -0.167 | [-0.433, +0.133] |  |
| learned - raw | RMS jerk | -102.797 | [-121.636, -82.223] | ✓ |
| reduced - raw | tracking NRMSE | -0.060 | [-0.128, +0.008] |  |
| reduced - raw | correct direction % | -8.224 | [-15.360, -1.554] | ✗ |
| reduced - raw | direction precision | +0.006 | [-0.160, +0.172] |  |
| reduced - raw | moving during cue % | -21.142 | [-31.570, -10.613] | ✗ |
| reduced - raw | wrong direction % | -12.918 | [-23.490, -2.257] | ✓ |
| reduced - raw | latency s | +0.891 | [-0.846, +2.200] |  |
| reduced - raw | false starts / trial | +0.100 | [-0.300, +0.467] |  |
| reduced - raw | RMS jerk | -94.850 | [-113.335, -75.560] | ✓ |

One subject (S105), two held-out runs, simulation only.
