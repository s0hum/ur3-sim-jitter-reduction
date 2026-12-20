# Fair comparison and trial-level statistics - S077 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 131.6 | -2.87 | 29.3 | 0.48 | 55.5 | 26.2 | 9.3 | 23.0 | 1.06 |
| Butterworth, Phase 5 params | 0.805 | 1.7 | -2.24 | 24.4 | 0.49 | 45.9 | 21.5 | 9.8 | 12.8 | 1.57 |
| Butterworth, re-tuned on the same sim logs | 0.829 | 1.3 | -2.10 | 22.8 | 0.47 | 44.8 | 22.0 | 9.3 | 12.4 | 1.79 |
| learned, command history only | 1.019 | 9.7 | -2.87 | 31.7 | 0.39 | 78.3 | 46.7 | 21.5 | 31.5 | 0.64 |
| learned, decoder probs only | 1.000 | 8.7 | -2.52 | 27.7 | 0.32 | 86.7 | 59.0 | 17.1 | 18.9 | 1.65 |
| learned, probs + command (deployed) | 0.970 | 8.8 | -2.71 | 31.6 | 0.37 | 84.5 | 53.0 | 23.4 | 21.3 | 1.62 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.002 | [-0.068, +0.070] |  |
| learned - reduced | correct direction % | +5.646 | [-1.419, +12.653] |  |
| learned - reduced | direction precision | -0.134 | [-0.282, +0.001] |  |
| learned - reduced | moving during cue % | +16.903 | [+6.039, +27.621] | ✓ |
| learned - reduced | wrong direction % | +11.257 | [+0.724, +22.821] | ✗ |
| learned - reduced | latency s | -0.522 | [-0.900, -0.151] | ✓ |
| learned - reduced | false starts / trial | +0.300 | [-0.033, +0.633] |  |
| learned - reduced | RMS jerk | +5.532 | [-3.879, +14.809] |  |
| learned - raw | tracking NRMSE | -0.018 | [-0.085, +0.046] |  |
| learned - raw | correct direction % | +0.446 | [-6.610, +7.086] |  |
| learned - raw | direction precision | -0.142 | [-0.279, -0.012] | ✗ |
| learned - raw | moving during cue % | +7.856 | [-2.757, +18.750] |  |
| learned - raw | wrong direction % | +7.410 | [-2.810, +18.435] |  |
| learned - raw | latency s | -0.029 | [-0.395, +0.309] |  |
| learned - raw | false starts / trial | +0.367 | [-0.067, +0.833] |  |
| learned - raw | RMS jerk | -84.281 | [-99.809, -69.667] | ✓ |
| reduced - raw | tracking NRMSE | -0.020 | [-0.038, -0.001] | ✓ |
| reduced - raw | correct direction % | -5.200 | [-7.897, -2.766] | ✗ |
| reduced - raw | direction precision | -0.012 | [-0.061, +0.027] |  |
| reduced - raw | moving during cue % | -9.047 | [-13.251, -4.943] | ✗ |
| reduced - raw | wrong direction % | -3.848 | [-7.213, -0.724] | ✓ |
| reduced - raw | latency s | +0.478 | [+0.363, +0.656] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.200, +0.333] |  |
| reduced - raw | RMS jerk | -89.813 | [-104.853, -74.650] | ✓ |

One subject (S077), two held-out runs, simulation only.
