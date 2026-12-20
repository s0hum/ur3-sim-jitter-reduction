# Fair comparison and trial-level statistics - S027 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.918 | 110.9 | -2.53 | 22.5 | 0.46 | 50.0 | 27.5 | 6.8 | 15.8 | 1.94 |
| Butterworth, Phase 5 params | 0.891 | 1.5 | -2.03 | 18.1 | 0.42 | 43.1 | 25.0 | 8.8 | 11.2 | 2.26 |
| Butterworth, re-tuned on the same sim logs | 0.891 | 1.5 | -2.03 | 18.1 | 0.42 | 43.1 | 25.0 | 8.8 | 11.2 | 2.26 |
| learned, command history only | 0.703 | 3.3 | -1.80 | 9.0 | 0.44 | 12.1 | 3.1 | 2.4 | 5.1 | 2.66 |
| learned, decoder probs only | 0.748 | 4.7 | -2.05 | 7.2 | 0.36 | 18.0 | 10.8 | 2.4 | 6.1 | 2.25 |
| learned, probs + command (deployed) | 0.736 | 5.1 | -2.09 | 10.9 | 0.39 | 21.8 | 10.9 | 3.4 | 8.7 | 2.19 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.156 | [-0.244, -0.078] | ✓ |
| learned - reduced | correct direction % | -8.270 | [-15.237, -2.167] | ✗ |
| learned - reduced | direction precision | +0.074 | [-0.171, +0.336] |  |
| learned - reduced | moving during cue % | -26.538 | [-36.691, -16.413] | ✗ |
| learned - reduced | wrong direction % | -18.268 | [-28.313, -8.800] | ✓ |
| learned - reduced | latency s | -0.480 | [-1.007, -0.033] | ✓ |
| learned - reduced | false starts / trial | -0.433 | [-0.767, -0.167] | ✓ |
| learned - reduced | RMS jerk | -8.571 | [-15.613, -2.302] | ✓ |
| learned - raw | tracking NRMSE | -0.190 | [-0.281, -0.111] | ✓ |
| learned - raw | correct direction % | -14.941 | [-23.086, -7.684] | ✗ |
| learned - raw | direction precision | +0.034 | [-0.195, +0.282] |  |
| learned - raw | moving during cue % | -37.041 | [-47.334, -26.548] | ✗ |
| learned - raw | wrong direction % | -22.100 | [-32.265, -12.642] | ✓ |
| learned - raw | latency s | +0.071 | [-0.445, +0.567] |  |
| learned - raw | false starts / trial | -0.300 | [-0.567, -0.067] | ✓ |
| learned - raw | RMS jerk | -88.422 | [-103.433, -73.124] | ✓ |
| reduced - raw | tracking NRMSE | -0.034 | [-0.057, -0.012] | ✓ |
| reduced - raw | correct direction % | -6.671 | [-9.104, -4.360] | ✗ |
| reduced - raw | direction precision | -0.006 | [-0.047, +0.037] |  |
| reduced - raw | moving during cue % | -10.503 | [-14.018, -7.351] | ✗ |
| reduced - raw | wrong direction % | -3.832 | [-6.206, -1.588] | ✓ |
| reduced - raw | latency s | +0.514 | [+0.412, +0.647] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.200, +0.467] |  |
| reduced - raw | RMS jerk | -79.851 | [-95.454, -64.444] | ✓ |

One subject (S027), two held-out runs, simulation only.
