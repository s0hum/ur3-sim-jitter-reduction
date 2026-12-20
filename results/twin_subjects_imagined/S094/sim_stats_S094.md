# Fair comparison and trial-level statistics - S094 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.904 | 132.3 | -2.85 | 39.8 | 0.56 | 75.6 | 35.7 | 11.2 | 27.9 | 1.25 |
| Butterworth, Phase 5 params | 0.858 | 1.0 | -2.16 | 33.9 | 0.53 | 68.1 | 34.2 | 13.2 | 19.1 | 1.82 |
| Butterworth, re-tuned on the same sim logs | 0.858 | 1.0 | -2.16 | 33.9 | 0.53 | 68.1 | 34.2 | 13.2 | 19.1 | 1.82 |
| learned, command history only | 0.807 | 0.4 | -2.27 | 26.7 | 0.56 | 49.5 | 22.9 | 10.7 | 12.8 | 1.81 |
| learned, decoder probs only | 0.846 | 0.4 | -2.15 | 46.4 | 0.65 | 71.3 | 24.9 | 7.3 | 11.4 | 1.29 |
| learned, probs + command (deployed) | 0.842 | 0.4 | -2.18 | 44.1 | 0.62 | 72.0 | 27.9 | 9.3 | 13.6 | 1.27 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.079 | [-0.163, +0.009] |  |
| learned - reduced | correct direction % | -0.176 | [-9.256, +8.771] |  |
| learned - reduced | direction precision | -0.035 | [-0.194, +0.109] |  |
| learned - reduced | moving during cue % | -8.439 | [-18.172, +1.658] |  |
| learned - reduced | wrong direction % | -8.263 | [-19.482, +3.102] |  |
| learned - reduced | latency s | -0.499 | [-0.954, -0.111] | ✓ |
| learned - reduced | false starts / trial | -0.100 | [-0.267, +0.067] |  |
| learned - reduced | RMS jerk | +1.487 | [-7.757, +10.688] |  |
| learned - raw | tracking NRMSE | -0.103 | [-0.205, +0.004] |  |
| learned - raw | correct direction % | -5.692 | [-16.834, +5.528] |  |
| learned - raw | direction precision | -0.082 | [-0.254, +0.080] |  |
| learned - raw | moving during cue % | -14.953 | [-26.245, -3.187] | ✗ |
| learned - raw | wrong direction % | -9.260 | [-21.357, +3.684] |  |
| learned - raw | latency s | -0.030 | [-0.574, +0.471] |  |
| learned - raw | false starts / trial | -0.133 | [-0.467, +0.200] |  |
| learned - raw | RMS jerk | -101.524 | [-112.604, -90.312] | ✓ |
| reduced - raw | tracking NRMSE | -0.025 | [-0.070, +0.018] |  |
| reduced - raw | correct direction % | -5.516 | [-10.725, +0.147] |  |
| reduced - raw | direction precision | -0.046 | [-0.143, +0.036] |  |
| reduced - raw | moving during cue % | -6.514 | [-11.647, -1.281] | ✗ |
| reduced - raw | wrong direction % | -0.997 | [-6.126, +4.413] |  |
| reduced - raw | latency s | +0.411 | [-0.036, +0.836] |  |
| reduced - raw | false starts / trial | -0.033 | [-0.333, +0.300] |  |
| reduced - raw | RMS jerk | -103.011 | [-115.526, -90.297] | ✓ |

One subject (S094), two held-out runs, simulation only.
