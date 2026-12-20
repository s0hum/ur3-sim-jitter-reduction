# Fair comparison and trial-level statistics - S035 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 110.6 | -2.83 | 24.9 | 0.50 | 50.0 | 25.0 | 14.0 | 16.5 | 1.44 |
| Butterworth, Phase 5 params | 0.810 | 1.5 | -2.09 | 23.4 | 0.50 | 47.1 | 23.7 | 12.1 | 12.6 | 1.39 |
| Butterworth, re-tuned on the same sim logs | 0.798 | 0.9 | -1.99 | 22.8 | 0.50 | 45.7 | 22.9 | 12.1 | 12.6 | 1.53 |
| learned, command history only | 0.688 | 0.1 | -2.18 | 13.3 | 0.61 | 20.9 | 7.6 | 3.7 | 3.8 | 1.07 |
| learned, decoder probs only | 0.634 | 0.2 | -2.02 | 49.8 | 0.84 | 59.1 | 9.3 | 5.6 | 7.4 | 0.66 |
| learned, probs + command (deployed) | 0.647 | 0.2 | -1.90 | 50.4 | 0.83 | 60.6 | 10.2 | 7.0 | 8.3 | 0.65 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.174 | [-0.265, -0.081] | ✓ |
| learned - reduced | correct direction % | +30.530 | [+15.264, +45.254] | ✓ |
| learned - reduced | direction precision | +0.265 | [+0.069, +0.455] | ✓ |
| learned - reduced | moving during cue % | +21.926 | [+7.747, +36.375] | ✓ |
| learned - reduced | wrong direction % | -8.605 | [-16.530, -0.703] | ✓ |
| learned - reduced | latency s | -0.577 | [-1.224, +0.071] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.567, -0.033] | ✓ |
| learned - reduced | RMS jerk | -10.044 | [-18.210, -1.830] | ✓ |
| learned - raw | tracking NRMSE | -0.222 | [-0.320, -0.119] | ✓ |
| learned - raw | correct direction % | +25.965 | [+10.293, +41.333] | ✓ |
| learned - raw | direction precision | +0.303 | [+0.113, +0.480] | ✓ |
| learned - raw | moving during cue % | +12.719 | [-1.955, +28.068] |  |
| learned - raw | wrong direction % | -13.247 | [-21.571, -5.289] | ✓ |
| learned - raw | latency s | -0.224 | [-0.762, +0.323] |  |
| learned - raw | false starts / trial | -0.467 | [-0.800, -0.133] | ✓ |
| learned - raw | RMS jerk | -91.225 | [-104.566, -76.879] | ✓ |
| reduced - raw | tracking NRMSE | -0.048 | [-0.072, -0.024] | ✓ |
| reduced - raw | correct direction % | -4.565 | [-7.058, -2.223] | ✗ |
| reduced - raw | direction precision | -0.032 | [-0.076, +0.008] |  |
| reduced - raw | moving during cue % | -9.207 | [-12.555, -6.200] | ✗ |
| reduced - raw | wrong direction % | -4.642 | [-7.952, -1.807] | ✓ |
| reduced - raw | latency s | +0.394 | [+0.252, +0.552] | ✗ |
| reduced - raw | false starts / trial | -0.167 | [-0.433, +0.133] |  |
| reduced - raw | RMS jerk | -81.181 | [-95.323, -66.756] | ✓ |

One subject (S035), two held-out runs, simulation only.
