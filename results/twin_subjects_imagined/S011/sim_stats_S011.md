# Fair comparison and trial-level statistics - S011 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.829 | 87.4 | -3.46 | 10.1 | 0.32 | 20.0 | 9.9 | 9.3 | 14.5 | 0.12 |
| Butterworth, Phase 5 params | 0.801 | 2.0 | -3.06 | 9.2 | 0.36 | 18.4 | 9.2 | 15.1 | 11.6 | 0.30 |
| Butterworth, re-tuned on the same sim logs | 0.780 | 0.7 | -2.14 | 8.3 | 0.39 | 16.2 | 7.9 | 10.2 | 7.8 | 0.68 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.940 | 3.1 | -2.05 | 0.2 | 0.04 | 38.8 | 38.5 | 6.3 | 0.0 | 3.12 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.044 | [-0.087, -0.008] | ✓ |
| learned - reduced | correct direction % | -1.677 | [-4.527, +0.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -8.061 | [-14.668, -2.440] | ✗ |
| learned - reduced | wrong direction % | -6.384 | [-12.470, -1.300] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.267, -0.033] | ✓ |
| learned - reduced | RMS jerk | -6.722 | [-12.029, -1.490] | ✓ |
| learned - raw | tracking NRMSE | -0.108 | [-0.161, -0.059] | ✓ |
| learned - raw | correct direction % | -10.104 | [-16.391, -4.552] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -20.052 | [-29.748, -10.970] | ✗ |
| learned - raw | wrong direction % | -9.947 | [-16.008, -4.607] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.567 | [-0.800, -0.333] | ✓ |
| learned - raw | RMS jerk | -68.474 | [-93.501, -43.545] | ✓ |
| reduced - raw | tracking NRMSE | -0.064 | [-0.107, -0.023] | ✓ |
| reduced - raw | correct direction % | -8.428 | [-13.857, -3.737] | ✗ |
| reduced - raw | direction precision | -0.316 | [-0.635, -0.060] | ✗ |
| reduced - raw | moving during cue % | -11.991 | [-20.088, -4.079] | ✗ |
| reduced - raw | wrong direction % | -3.563 | [-9.429, +2.241] |  |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.433 | [-0.667, -0.200] | ✓ |
| reduced - raw | RMS jerk | -61.752 | [-86.034, -38.290] | ✓ |

One subject (S011), two held-out runs, simulation only.
