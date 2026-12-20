# Fair comparison and trial-level statistics - S006 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 156.1 | -3.41 | 12.4 | 0.30 | 56.7 | 44.2 | 9.8 | 29.1 | 0.25 |
| Butterworth, Phase 5 params | 0.889 | 0.4 | -2.17 | 12.8 | 0.35 | 47.9 | 35.1 | 11.7 | 10.4 | 0.56 |
| Butterworth, re-tuned on the same sim logs | 0.889 | 0.4 | -2.17 | 12.8 | 0.35 | 47.9 | 35.1 | 11.7 | 10.4 | 0.56 |
| learned, command history only | 1.211 | 11.8 | -2.73 | 13.8 | 0.15 | 92.5 | 78.7 | 34.1 | 41.2 | 1.43 |
| learned, decoder probs only | 0.784 | 4.0 | -2.59 | 1.4 | 0.42 | 17.4 | 15.9 | 9.3 | 1.7 | 1.24 |
| learned, probs + command (deployed) | 0.810 | 6.8 | -3.15 | 5.2 | 0.32 | 22.7 | 17.5 | 17.6 | 9.2 | 1.68 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.196 | [-0.253, -0.141] | ✓ |
| learned - reduced | correct direction % | -6.951 | [-14.811, -0.265] | ✗ |
| learned - reduced | direction precision | +0.033 | [-0.034, +0.119] |  |
| learned - reduced | moving during cue % | -34.545 | [-47.657, -21.606] | ✗ |
| learned - reduced | wrong direction % | -27.594 | [-38.789, -16.992] | ✓ |
| learned - reduced | latency s | +2.007 | [+0.960, +3.040] | ✗ |
| learned - reduced | false starts / trial | +0.233 | [-0.067, +0.567] |  |
| learned - reduced | RMS jerk | -17.913 | [-25.101, -10.797] | ✓ |
| learned - raw | tracking NRMSE | -0.261 | [-0.331, -0.187] | ✓ |
| learned - raw | correct direction % | -10.195 | [-17.121, -4.122] | ✗ |
| learned - raw | direction precision | +0.131 | [+0.035, +0.248] | ✓ |
| learned - raw | moving during cue % | -49.175 | [-60.314, -37.908] | ✗ |
| learned - raw | wrong direction % | -38.979 | [-51.140, -27.192] | ✓ |
| learned - raw | latency s | +0.383 | [-0.137, +1.167] |  |
| learned - raw | false starts / trial | +0.033 | [-0.333, +0.400] |  |
| learned - raw | RMS jerk | -132.925 | [-150.864, -115.778] | ✓ |
| reduced - raw | tracking NRMSE | -0.065 | [-0.138, +0.010] |  |
| reduced - raw | correct direction % | -3.244 | [-11.454, +4.688] |  |
| reduced - raw | direction precision | +0.010 | [-0.121, +0.146] |  |
| reduced - raw | moving during cue % | -14.630 | [-26.853, -2.836] | ✗ |
| reduced - raw | wrong direction % | -11.386 | [-21.822, -0.919] | ✓ |
| reduced - raw | latency s | +0.646 | [-1.180, +2.243] |  |
| reduced - raw | false starts / trial | -0.200 | [-0.600, +0.200] |  |
| reduced - raw | RMS jerk | -115.013 | [-135.643, -94.947] | ✓ |

One subject (S006), two held-out runs, simulation only.
