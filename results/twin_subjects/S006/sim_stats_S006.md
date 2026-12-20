# Fair comparison and trial-level statistics - S006 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 113.0 | -3.12 | 8.3 | 0.24 | 40.9 | 32.7 | 6.8 | 13.8 | 0.50 |
| Butterworth, Phase 5 params | 0.846 | 1.4 | -2.24 | 7.2 | 0.27 | 33.2 | 26.0 | 6.3 | 8.0 | 0.66 |
| Butterworth, re-tuned on the same sim logs | 0.853 | 2.5 | -2.36 | 8.0 | 0.29 | 34.2 | 26.2 | 9.8 | 10.2 | 0.81 |
| learned, command history only | 1.089 | 1.1 | -2.48 | 16.1 | 0.21 | 78.5 | 62.4 | 15.6 | 13.3 | 0.79 |
| learned, decoder probs only | 0.975 | 1.0 | -2.27 | 18.0 | 0.27 | 66.0 | 48.1 | 13.2 | 13.8 | 1.73 |
| learned, probs + command (deployed) | 0.966 | 1.0 | -2.30 | 18.0 | 0.27 | 64.9 | 46.9 | 13.7 | 15.3 | 1.56 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.020 | [-0.055, +0.096] |  |
| learned - reduced | correct direction % | +2.380 | [-5.677, +10.843] |  |
| learned - reduced | direction precision | +0.019 | [-0.220, +0.261] |  |
| learned - reduced | moving during cue % | +7.455 | [-6.583, +20.973] |  |
| learned - reduced | wrong direction % | +5.075 | [-7.765, +17.749] |  |
| learned - reduced | latency s | +1.000 | [-0.620, +1.920] |  |
| learned - reduced | false starts / trial | +0.333 | [+0.000, +0.667] |  |
| learned - reduced | RMS jerk | +4.841 | [-6.193, +15.525] |  |
| learned - raw | tracking NRMSE | -0.019 | [-0.101, +0.063] |  |
| learned - raw | correct direction % | +1.747 | [-6.053, +10.162] |  |
| learned - raw | direction precision | +0.060 | [-0.142, +0.258] |  |
| learned - raw | moving during cue % | +0.182 | [-13.756, +13.594] |  |
| learned - raw | wrong direction % | -1.565 | [-15.485, +11.998] |  |
| learned - raw | latency s | +1.465 | [+0.590, +2.115] | ✗ |
| learned - raw | false starts / trial | +0.400 | [+0.100, +0.700] | ✗ |
| learned - raw | RMS jerk | -75.693 | [-96.210, -54.338] | ✓ |
| reduced - raw | tracking NRMSE | -0.039 | [-0.062, -0.019] | ✓ |
| reduced - raw | correct direction % | -0.632 | [-2.526, +0.933] |  |
| reduced - raw | direction precision | +0.009 | [-0.042, +0.077] |  |
| reduced - raw | moving during cue % | -7.273 | [-11.202, -3.454] | ✗ |
| reduced - raw | wrong direction % | -6.641 | [-10.544, -3.160] | ✓ |
| reduced - raw | latency s | +0.266 | [+0.097, +0.483] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.167, +0.300] |  |
| reduced - raw | RMS jerk | -80.534 | [-99.745, -61.383] | ✓ |

One subject (S006), two held-out runs, simulation only.
