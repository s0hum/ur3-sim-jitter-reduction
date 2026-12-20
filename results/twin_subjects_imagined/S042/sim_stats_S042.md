# Fair comparison and trial-level statistics - S042 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 122.9 | -2.46 | 55.8 | 0.75 | 74.5 | 18.7 | 9.8 | 23.5 | 1.25 |
| Butterworth, Phase 5 params | 0.814 | 1.6 | -2.19 | 52.2 | 0.73 | 71.4 | 19.2 | 10.2 | 18.9 | 1.48 |
| Butterworth, re-tuned on the same sim logs | 0.799 | 0.4 | -2.13 | 46.1 | 0.73 | 62.3 | 16.3 | 9.3 | 14.1 | 1.60 |
| learned, command history only | 0.725 | 0.2 | -1.92 | 17.8 | 0.77 | 22.2 | 4.4 | 2.4 | 3.9 | 2.80 |
| learned, decoder probs only | 0.765 | 0.3 | -2.02 | 50.3 | 0.82 | 61.2 | 10.9 | 9.3 | 6.5 | 1.68 |
| learned, probs + command (deployed) | 0.664 | 0.3 | -1.95 | 53.1 | 0.92 | 57.7 | 4.6 | 6.8 | 5.8 | 1.58 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.117 | [-0.209, -0.036] | ✓ |
| learned - reduced | correct direction % | +1.657 | [-9.501, +12.591] |  |
| learned - reduced | direction precision | +0.104 | [+0.001, +0.220] | ✓ |
| learned - reduced | moving during cue % | -4.861 | [-16.104, +5.727] |  |
| learned - reduced | wrong direction % | -6.519 | [-14.540, +0.537] |  |
| learned - reduced | latency s | +0.025 | [-0.443, +0.486] |  |
| learned - reduced | false starts / trial | -0.267 | [-0.533, -0.033] | ✓ |
| learned - reduced | RMS jerk | -7.741 | [-15.079, -0.257] | ✓ |
| learned - raw | tracking NRMSE | -0.160 | [-0.258, -0.074] | ✓ |
| learned - raw | correct direction % | -4.829 | [-15.994, +6.385] |  |
| learned - raw | direction precision | +0.130 | [+0.034, +0.235] | ✓ |
| learned - raw | moving during cue % | -17.268 | [-28.258, -6.518] | ✗ |
| learned - raw | wrong direction % | -12.439 | [-20.345, -5.996] | ✓ |
| learned - raw | latency s | +0.223 | [-0.325, +0.730] |  |
| learned - raw | false starts / trial | -0.100 | [-0.367, +0.167] |  |
| learned - raw | RMS jerk | -98.863 | [-114.388, -83.232] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.072, -0.015] | ✓ |
| reduced - raw | correct direction % | -6.487 | [-9.877, -2.864] | ✗ |
| reduced - raw | direction precision | +0.025 | [-0.019, +0.068] |  |
| reduced - raw | moving during cue % | -12.407 | [-17.676, -7.480] | ✗ |
| reduced - raw | wrong direction % | -5.920 | [-9.681, -2.493] | ✓ |
| reduced - raw | latency s | +0.264 | [-0.097, +0.528] |  |
| reduced - raw | false starts / trial | +0.167 | [-0.133, +0.500] |  |
| reduced - raw | RMS jerk | -91.122 | [-106.175, -76.462] | ✓ |

One subject (S042), two held-out runs, simulation only.
