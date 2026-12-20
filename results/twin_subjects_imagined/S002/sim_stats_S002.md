# Fair comparison and trial-level statistics - S002 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.952 | 115.6 | -2.64 | 20.6 | 0.41 | 55.3 | 34.7 | 11.2 | 16.2 | 1.88 |
| Butterworth, Phase 5 params | 0.914 | 1.5 | -2.31 | 19.2 | 0.41 | 51.9 | 32.7 | 13.2 | 12.8 | 2.07 |
| Butterworth, re-tuned on the same sim logs | 0.880 | 0.4 | -2.14 | 16.8 | 0.40 | 47.5 | 30.7 | 11.2 | 9.7 | 1.46 |
| learned, command history only | 0.711 | 0.1 | -1.73 | 1.8 | 0.50 | 4.1 | 2.3 | 2.4 | 1.0 | 0.08 |
| learned, decoder probs only | 0.713 | 0.1 | -1.67 | 3.2 | 0.42 | 7.5 | 4.3 | 1.0 | 1.2 | 1.32 |
| learned, probs + command (deployed) | 1.055 | 0.4 | -2.35 | 23.3 | 0.30 | 75.1 | 51.8 | 12.7 | 14.1 | 0.96 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.030 | [-0.144, +0.081] |  |
| learned - reduced | correct direction % | +0.440 | [-11.653, +13.747] |  |
| learned - reduced | direction precision | -0.023 | [-0.245, +0.205] |  |
| learned - reduced | moving during cue % | +2.338 | [-11.632, +16.576] |  |
| learned - reduced | wrong direction % | +1.898 | [-14.064, +17.259] |  |
| learned - reduced | latency s | +0.343 | [-1.060, +1.657] |  |
| learned - reduced | false starts / trial | +0.300 | [-0.067, +0.667] |  |
| learned - reduced | RMS jerk | +1.153 | [-8.837, +10.928] |  |
| learned - raw | tracking NRMSE | -0.058 | [-0.161, +0.039] |  |
| learned - raw | correct direction % | -1.909 | [-13.481, +10.152] |  |
| learned - raw | direction precision | -0.043 | [-0.238, +0.163] |  |
| learned - raw | moving during cue % | -2.383 | [-16.382, +11.261] |  |
| learned - raw | wrong direction % | -0.474 | [-16.120, +14.303] |  |
| learned - raw | latency s | +1.140 | [+0.102, +2.176] | ✗ |
| learned - raw | false starts / trial | +0.100 | [-0.167, +0.367] |  |
| learned - raw | RMS jerk | -83.242 | [-97.374, -69.031] | ✓ |
| reduced - raw | tracking NRMSE | -0.029 | [-0.081, +0.027] |  |
| reduced - raw | correct direction % | -2.348 | [-9.715, +5.452] |  |
| reduced - raw | direction precision | -0.021 | [-0.088, +0.043] |  |
| reduced - raw | moving during cue % | -4.720 | [-15.396, +5.706] |  |
| reduced - raw | wrong direction % | -2.372 | [-9.321, +4.562] |  |
| reduced - raw | latency s | +0.843 | [+0.435, +1.230] | ✗ |
| reduced - raw | false starts / trial | -0.200 | [-0.567, +0.167] |  |
| reduced - raw | RMS jerk | -84.395 | [-100.906, -67.847] | ✓ |

One subject (S002), two held-out runs, simulation only.
