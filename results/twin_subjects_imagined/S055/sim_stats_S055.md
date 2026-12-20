# Fair comparison and trial-level statistics - S055 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.813 | 128.9 | -2.41 | 27.0 | 0.56 | 45.8 | 18.8 | 9.8 | 24.7 | 0.94 |
| Butterworth, Phase 5 params | 0.762 | 1.7 | -2.01 | 23.1 | 0.56 | 39.5 | 16.3 | 11.7 | 13.3 | 1.33 |
| Butterworth, re-tuned on the same sim logs | 0.748 | 1.0 | -2.00 | 22.0 | 0.56 | 37.1 | 15.1 | 12.2 | 12.4 | 1.33 |
| learned, command history only | 0.709 | 3.0 | -1.68 | 4.4 | 0.78 | 5.7 | 1.3 | 3.4 | 2.9 | 1.78 |
| learned, decoder probs only | 0.828 | 5.5 | -2.18 | 6.9 | 0.25 | 30.1 | 23.2 | 6.8 | 9.0 | 2.62 |
| learned, probs + command (deployed) | 0.842 | 7.5 | -2.22 | 8.4 | 0.23 | 37.1 | 28.7 | 10.2 | 14.3 | 2.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.099 | [+0.019, +0.186] | ✗ |
| learned - reduced | correct direction % | -16.400 | [-27.088, -6.903] | ✗ |
| learned - reduced | direction precision | -0.691 | [-0.883, -0.478] | ✗ |
| learned - reduced | moving during cue % | -4.903 | [-15.254, +4.037] |  |
| learned - reduced | wrong direction % | +11.497 | [-0.750, +23.148] |  |
| learned - reduced | latency s | -1.507 | [-2.220, -0.960] | ✓ |
| learned - reduced | false starts / trial | +0.233 | [-0.100, +0.567] |  |
| learned - reduced | RMS jerk | +5.872 | [-1.596, +13.435] |  |
| learned - raw | tracking NRMSE | +0.016 | [-0.066, +0.104] |  |
| learned - raw | correct direction % | -21.409 | [-30.540, -12.774] | ✗ |
| learned - raw | direction precision | -0.483 | [-0.692, -0.262] | ✗ |
| learned - raw | moving during cue % | -19.126 | [-29.968, -9.561] | ✗ |
| learned - raw | wrong direction % | +2.283 | [-8.811, +13.289] |  |
| learned - raw | latency s | -0.247 | [-0.500, -0.120] | ✓ |
| learned - raw | false starts / trial | -0.033 | [-0.367, +0.333] |  |
| learned - raw | RMS jerk | -87.747 | [-110.891, -65.317] | ✓ |
| reduced - raw | tracking NRMSE | -0.083 | [-0.137, -0.033] | ✓ |
| reduced - raw | correct direction % | -5.009 | [-10.468, +1.476] |  |
| reduced - raw | direction precision | +0.067 | [-0.034, +0.172] |  |
| reduced - raw | moving during cue % | -14.223 | [-21.515, -6.804] | ✗ |
| reduced - raw | wrong direction % | -9.214 | [-14.506, -3.880] | ✓ |
| reduced - raw | latency s | +0.993 | [+0.712, +1.303] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.533, +0.033] |  |
| reduced - raw | RMS jerk | -93.619 | [-115.486, -72.727] | ✓ |

One subject (S055), two held-out runs, simulation only.
