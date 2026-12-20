# Fair comparison and trial-level statistics - S028 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.792 | 124.9 | -3.38 | 37.6 | 0.68 | 51.6 | 14.0 | 8.8 | 18.9 | 1.24 |
| Butterworth, Phase 5 params | 0.756 | 1.6 | -2.19 | 31.9 | 0.70 | 42.7 | 10.8 | 8.8 | 11.2 | 1.67 |
| Butterworth, re-tuned on the same sim logs | 0.756 | 1.6 | -2.19 | 31.9 | 0.70 | 42.7 | 10.8 | 8.8 | 11.2 | 1.67 |
| learned, command history only | 0.736 | 0.4 | -2.04 | 10.0 | 0.39 | 14.4 | 4.4 | 3.9 | 0.5 | 1.87 |
| learned, decoder probs only | 0.736 | 0.5 | -1.89 | 29.3 | 0.89 | 34.5 | 5.2 | 3.9 | 4.6 | 1.66 |
| learned, probs + command (deployed) | 0.758 | 0.7 | -2.22 | 35.6 | 0.81 | 45.4 | 9.7 | 8.3 | 6.3 | 0.85 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.034 | [-0.100, +0.035] |  |
| learned - reduced | correct direction % | -4.004 | [-14.511, +6.355] |  |
| learned - reduced | direction precision | -0.001 | [-0.164, +0.172] |  |
| learned - reduced | moving during cue % | -6.723 | [-19.001, +4.944] |  |
| learned - reduced | wrong direction % | -2.719 | [-8.577, +3.176] |  |
| learned - reduced | latency s | -0.846 | [-1.486, -0.305] | ✓ |
| learned - reduced | false starts / trial | -0.033 | [-0.367, +0.300] |  |
| learned - reduced | RMS jerk | -6.709 | [-15.052, +1.763] |  |
| learned - raw | tracking NRMSE | -0.066 | [-0.134, +0.002] |  |
| learned - raw | correct direction % | -9.758 | [-21.717, +2.040] |  |
| learned - raw | direction precision | -0.046 | [-0.194, +0.104] |  |
| learned - raw | moving during cue % | -15.533 | [-29.001, -2.409] | ✗ |
| learned - raw | wrong direction % | -5.775 | [-12.177, +0.356] |  |
| learned - raw | latency s | -0.296 | [-0.920, +0.276] |  |
| learned - raw | false starts / trial | +0.033 | [-0.367, +0.433] |  |
| learned - raw | RMS jerk | -95.240 | [-112.744, -77.708] | ✓ |
| reduced - raw | tracking NRMSE | -0.032 | [-0.057, -0.007] | ✓ |
| reduced - raw | correct direction % | -5.754 | [-7.925, -3.393] | ✗ |
| reduced - raw | direction precision | +0.019 | [-0.032, +0.085] |  |
| reduced - raw | moving during cue % | -8.810 | [-12.128, -5.433] | ✗ |
| reduced - raw | wrong direction % | -3.056 | [-5.277, -0.962] | ✓ |
| reduced - raw | latency s | +0.392 | [+0.312, +0.483] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.200, +0.333] |  |
| reduced - raw | RMS jerk | -88.531 | [-107.651, -70.727] | ✓ |

One subject (S028), two held-out runs, simulation only.
