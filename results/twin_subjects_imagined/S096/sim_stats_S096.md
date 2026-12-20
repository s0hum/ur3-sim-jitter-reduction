# Fair comparison and trial-level statistics - S096 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.074 | 155.6 | -2.87 | 19.7 | 0.27 | 71.6 | 51.9 | 15.9 | 34.4 | 0.63 |
| Butterworth, Phase 5 params | 0.991 | 0.5 | -2.30 | 15.6 | 0.24 | 62.3 | 46.7 | 15.4 | 15.0 | 1.26 |
| Butterworth, re-tuned on the same sim logs | 1.047 | 2.5 | -2.59 | 18.4 | 0.27 | 67.6 | 49.2 | 17.7 | 18.4 | 0.71 |
| learned, command history only | 1.130 | 11.1 | -2.70 | 14.7 | 0.20 | 75.2 | 60.5 | 30.3 | 41.0 | 1.61 |
| learned, decoder probs only | 1.191 | 8.1 | -2.54 | 18.6 | 0.19 | 96.6 | 78.1 | 14.9 | 21.5 | 1.13 |
| learned, probs + command (deployed) | 0.869 | 3.5 | -1.90 | 3.8 | 0.12 | 28.6 | 24.8 | 4.2 | 3.8 | 1.40 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.179 | [-0.290, -0.061] | ✓ |
| learned - reduced | correct direction % | -9.632 | [-22.731, +2.915] |  |
| learned - reduced | direction precision | -0.077 | [-0.307, +0.154] |  |
| learned - reduced | moving during cue % | -35.587 | [-51.739, -19.217] | ✗ |
| learned - reduced | wrong direction % | -25.954 | [-39.266, -12.872] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.600, -0.033] | ✓ |
| learned - reduced | RMS jerk | -9.507 | [-17.846, -1.178] | ✓ |
| learned - raw | tracking NRMSE | -0.254 | [-0.371, -0.130] | ✓ |
| learned - raw | correct direction % | -16.479 | [-28.782, -3.683] | ✗ |
| learned - raw | direction precision | -0.225 | [-0.485, +0.036] |  |
| learned - raw | moving during cue % | -50.447 | [-65.476, -34.166] | ✗ |
| learned - raw | wrong direction % | -33.968 | [-50.236, -16.853] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.800 | [-1.167, -0.433] | ✓ |
| learned - raw | RMS jerk | -132.046 | [-148.056, -114.689] | ✓ |
| reduced - raw | tracking NRMSE | -0.075 | [-0.175, +0.029] |  |
| reduced - raw | correct direction % | -6.846 | [-17.837, +3.260] |  |
| reduced - raw | direction precision | -0.067 | [-0.188, +0.041] |  |
| reduced - raw | moving during cue % | -14.860 | [-29.391, -0.858] | ✗ |
| reduced - raw | wrong direction % | -8.014 | [-23.269, +7.757] |  |
| reduced - raw | latency s | +1.507 | [+0.420, +2.680] | ✗ |
| reduced - raw | false starts / trial | -0.500 | [-0.867, -0.167] | ✓ |
| reduced - raw | RMS jerk | -122.540 | [-137.017, -106.588] | ✓ |

One subject (S096), two held-out runs, simulation only.
