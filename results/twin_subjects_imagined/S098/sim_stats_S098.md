# Fair comparison and trial-level statistics - S098 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.979 | 145.0 | -2.91 | 15.7 | 0.26 | 58.3 | 42.6 | 13.2 | 26.7 | 0.44 |
| Butterworth, Phase 5 params | 0.911 | 1.9 | -2.32 | 15.9 | 0.29 | 52.7 | 36.8 | 18.0 | 17.9 | 0.62 |
| Butterworth, re-tuned on the same sim logs | 0.888 | 1.1 | -2.24 | 15.8 | 0.30 | 50.5 | 34.7 | 16.1 | 15.3 | 1.21 |
| learned, command history only | 0.821 | 1.8 | -2.10 | 12.6 | 0.37 | 33.5 | 20.8 | 9.3 | 8.7 | 0.52 |
| learned, decoder probs only | 0.803 | 1.5 | -2.06 | 5.9 | 0.29 | 21.0 | 15.1 | 8.8 | 5.1 | 0.62 |
| learned, probs + command (deployed) | 0.917 | 2.5 | -2.68 | 9.4 | 0.21 | 43.7 | 34.3 | 21.5 | 12.6 | 1.14 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.030 | [-0.095, +0.033] |  |
| learned - reduced | correct direction % | -5.888 | [-15.932, +3.992] |  |
| learned - reduced | direction precision | -0.082 | [-0.262, +0.105] |  |
| learned - reduced | moving during cue % | -17.458 | [-28.104, -5.588] | ✗ |
| learned - reduced | wrong direction % | -11.570 | [-21.463, -2.474] | ✓ |
| learned - reduced | latency s | +1.373 | [+0.250, +2.717] | ✗ |
| learned - reduced | false starts / trial | +0.167 | [-0.300, +0.633] |  |
| learned - reduced | RMS jerk | -0.373 | [-8.971, +8.464] |  |
| learned - raw | tracking NRMSE | -0.105 | [-0.167, -0.045] | ✓ |
| learned - raw | correct direction % | -6.887 | [-16.832, +3.029] |  |
| learned - raw | direction precision | -0.056 | [-0.219, +0.117] |  |
| learned - raw | moving during cue % | -25.495 | [-36.596, -13.173] | ✗ |
| learned - raw | wrong direction % | -18.608 | [-29.022, -9.154] | ✓ |
| learned - raw | latency s | +1.200 | [+0.253, +2.440] | ✗ |
| learned - raw | false starts / trial | +0.433 | [-0.133, +1.033] |  |
| learned - raw | RMS jerk | -105.599 | [-125.763, -85.138] | ✓ |
| reduced - raw | tracking NRMSE | -0.075 | [-0.105, -0.044] | ✓ |
| reduced - raw | correct direction % | -0.998 | [-3.412, +1.443] |  |
| reduced - raw | direction precision | +0.025 | [-0.037, +0.106] |  |
| reduced - raw | moving during cue % | -8.037 | [-13.111, -2.952] | ✗ |
| reduced - raw | wrong direction % | -7.039 | [-12.359, -1.597] | ✓ |
| reduced - raw | latency s | -0.238 | [-0.698, +0.132] |  |
| reduced - raw | false starts / trial | +0.267 | [-0.133, +0.667] |  |
| reduced - raw | RMS jerk | -105.226 | [-122.725, -87.613] | ✓ |

One subject (S098), two held-out runs, simulation only.
