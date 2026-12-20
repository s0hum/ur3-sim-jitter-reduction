# Fair comparison and trial-level statistics - S026 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 128.2 | -2.71 | 10.4 | 0.22 | 46.9 | 36.5 | 8.8 | 23.5 | 1.75 |
| Butterworth, Phase 5 params | 0.858 | 1.7 | -2.12 | 9.9 | 0.24 | 41.4 | 31.6 | 10.7 | 15.3 | 1.38 |
| Butterworth, re-tuned on the same sim logs | 0.842 | 1.0 | -2.13 | 9.8 | 0.25 | 39.6 | 29.7 | 8.8 | 12.8 | 1.52 |
| learned, command history only | 0.785 | 0.4 | -2.06 | 4.8 | 0.18 | 27.0 | 22.2 | 4.9 | 6.5 | 2.16 |
| learned, decoder probs only | 0.834 | 0.3 | -1.92 | 0.0 | 0.00 | 41.5 | 41.5 | 5.4 | 6.8 | nan |
| learned, probs + command (deployed) | 0.808 | 0.3 | -2.00 | 0.0 | 0.00 | 29.0 | 29.0 | 6.8 | 5.6 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.052 | [-0.093, -0.011] | ✓ |
| learned - reduced | correct direction % | -8.624 | [-14.527, -3.668] | ✗ |
| learned - reduced | direction precision | -0.154 | [-0.266, -0.057] | ✗ |
| learned - reduced | moving during cue % | -10.680 | [-18.948, -2.271] | ✗ |
| learned - reduced | wrong direction % | -2.056 | [-10.089, +5.769] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.267, +0.200] |  |
| learned - reduced | RMS jerk | -7.298 | [-13.500, -1.057] | ✓ |
| learned - raw | tracking NRMSE | -0.098 | [-0.146, -0.048] | ✓ |
| learned - raw | correct direction % | -10.394 | [-16.658, -5.025] | ✗ |
| learned - raw | direction precision | -0.177 | [-0.298, -0.073] | ✗ |
| learned - raw | moving during cue % | -17.543 | [-28.135, -6.253] | ✗ |
| learned - raw | wrong direction % | -7.149 | [-17.881, +3.746] |  |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.033 | [-0.367, +0.300] |  |
| learned - raw | RMS jerk | -96.024 | [-117.665, -74.857] | ✓ |
| reduced - raw | tracking NRMSE | -0.046 | [-0.063, -0.027] | ✓ |
| reduced - raw | correct direction % | -1.771 | [-3.033, -0.580] | ✗ |
| reduced - raw | direction precision | -0.014 | [-0.038, +0.013] |  |
| reduced - raw | moving during cue % | -6.864 | [-11.609, -2.290] | ✗ |
| reduced - raw | wrong direction % | -5.093 | [-9.325, -0.984] | ✓ |
| reduced - raw | latency s | +0.380 | [+0.246, +0.494] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.300, +0.300] |  |
| reduced - raw | RMS jerk | -88.726 | [-109.408, -69.109] | ✓ |

One subject (S026), two held-out runs, simulation only.
