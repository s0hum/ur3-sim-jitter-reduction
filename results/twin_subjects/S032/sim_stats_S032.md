# Fair comparison and trial-level statistics - S032 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.720 | 104.1 | -2.56 | 47.5 | 0.80 | 59.0 | 11.6 | 2.8 | 13.6 | 1.63 |
| Butterworth, Phase 5 params | 0.711 | 1.4 | -2.08 | 41.7 | 0.83 | 50.4 | 8.7 | 4.2 | 10.5 | 2.07 |
| Butterworth, re-tuned on the same sim logs | 0.712 | 0.8 | -1.97 | 39.0 | 0.84 | 46.5 | 7.4 | 2.8 | 9.8 | 2.21 |
| learned, command history only | 0.653 | 1.1 | -2.04 | 37.7 | 0.89 | 42.5 | 4.8 | 6.1 | 8.8 | 2.17 |
| learned, decoder probs only | 0.633 | 1.1 | -2.00 | 36.5 | 0.89 | 41.1 | 4.5 | 3.3 | 7.6 | 1.97 |
| learned, probs + command (deployed) | 0.627 | 1.1 | -1.96 | 39.0 | 0.91 | 43.3 | 4.2 | 3.3 | 7.2 | 1.98 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.072 | [-0.103, -0.040] | ✓ |
| learned - reduced | correct direction % | -2.169 | [-6.173, +1.751] |  |
| learned - reduced | direction precision | +0.045 | [-0.053, +0.126] |  |
| learned - reduced | moving during cue % | -5.702 | [-10.269, -1.130] | ✗ |
| learned - reduced | wrong direction % | -3.534 | [-5.976, -1.311] | ✓ |
| learned - reduced | latency s | -0.019 | [-0.091, +0.064] |  |
| learned - reduced | false starts / trial | -0.067 | [-0.233, +0.100] |  |
| learned - reduced | RMS jerk | -3.740 | [-9.489, +1.275] |  |
| learned - raw | tracking NRMSE | -0.074 | [-0.116, -0.030] | ✓ |
| learned - raw | correct direction % | -14.023 | [-19.021, -9.513] | ✗ |
| learned - raw | direction precision | +0.026 | [-0.077, +0.112] |  |
| learned - raw | moving during cue % | -21.125 | [-27.511, -14.986] | ✗ |
| learned - raw | wrong direction % | -7.102 | [-11.149, -3.442] | ✓ |
| learned - raw | latency s | +0.430 | [+0.291, +0.588] | ✗ |
| learned - raw | false starts / trial | +0.067 | [-0.100, +0.233] |  |
| learned - raw | RMS jerk | -85.602 | [-100.453, -71.316] | ✓ |
| reduced - raw | tracking NRMSE | -0.002 | [-0.023, +0.018] |  |
| reduced - raw | correct direction % | -11.854 | [-14.405, -9.346] | ✗ |
| reduced - raw | direction precision | -0.019 | [-0.053, +0.010] |  |
| reduced - raw | moving during cue % | -15.422 | [-19.363, -11.558] | ✗ |
| reduced - raw | wrong direction % | -3.568 | [-5.909, -1.414] | ✓ |
| reduced - raw | latency s | +0.442 | [+0.332, +0.559] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.033, +0.300] |  |
| reduced - raw | RMS jerk | -81.862 | [-97.666, -66.868] | ✓ |

One subject (S032), two held-out runs, simulation only.
