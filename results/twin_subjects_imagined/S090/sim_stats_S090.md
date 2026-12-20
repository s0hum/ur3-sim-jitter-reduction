# Fair comparison and trial-level statistics - S090 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 155.1 | -4.03 | 14.0 | 0.21 | 61.3 | 47.3 | 16.1 | 33.9 | 0.99 |
| Butterworth, Phase 5 params | 0.936 | 1.2 | -2.51 | 11.0 | 0.19 | 50.5 | 39.5 | 16.6 | 18.7 | 1.65 |
| Butterworth, re-tuned on the same sim logs | 0.935 | 1.2 | -2.90 | 10.9 | 0.19 | 50.5 | 39.6 | 17.6 | 18.7 | 0.82 |
| learned, command history only | 1.157 | 9.9 | -2.69 | 25.8 | 0.31 | 84.5 | 58.7 | 22.9 | 34.2 | 0.89 |
| learned, decoder probs only | 1.132 | 7.9 | -2.62 | 24.4 | 0.28 | 86.6 | 62.2 | 19.5 | 21.1 | 0.64 |
| learned, probs + command (deployed) | 0.791 | 4.2 | -1.85 | 3.9 | 0.26 | 14.0 | 10.1 | 6.3 | 3.9 | 0.39 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.133 | [-0.222, -0.043] | ✓ |
| learned - reduced | correct direction % | -5.483 | [-16.237, +4.907] |  |
| learned - reduced | direction precision | -0.333 | [-0.667, +0.000] |  |
| learned - reduced | moving during cue % | -25.758 | [-39.194, -11.627] | ✗ |
| learned - reduced | wrong direction % | -20.274 | [-32.066, -8.542] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.333, +0.133] |  |
| learned - reduced | RMS jerk | -12.444 | [-19.601, -5.698] | ✓ |
| learned - raw | tracking NRMSE | -0.266 | [-0.347, -0.187] | ✓ |
| learned - raw | correct direction % | -10.791 | [-20.741, +0.002] |  |
| learned - raw | direction precision | -0.233 | [-0.425, -0.066] | ✗ |
| learned - raw | moving during cue % | -52.476 | [-67.796, -35.385] | ✗ |
| learned - raw | wrong direction % | -41.686 | [-54.407, -28.814] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.800 | [-1.267, -0.367] | ✓ |
| learned - raw | RMS jerk | -130.505 | [-147.716, -112.650] | ✓ |
| reduced - raw | tracking NRMSE | -0.133 | [-0.199, -0.070] | ✓ |
| reduced - raw | correct direction % | -5.308 | [-12.287, +3.162] |  |
| reduced - raw | direction precision | +0.028 | [-0.114, +0.173] |  |
| reduced - raw | moving during cue % | -26.719 | [-39.068, -14.630] | ✗ |
| reduced - raw | wrong direction % | -21.411 | [-30.120, -12.971] | ✓ |
| reduced - raw | latency s | +1.200 | [+0.575, +1.700] | ✗ |
| reduced - raw | false starts / trial | -0.700 | [-1.200, -0.233] | ✓ |
| reduced - raw | RMS jerk | -118.061 | [-135.946, -99.754] | ✓ |

One subject (S090), two held-out runs, simulation only.
