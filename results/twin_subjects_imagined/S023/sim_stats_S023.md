# Fair comparison and trial-level statistics - S023 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.803 | 97.2 | -3.12 | 16.1 | 0.47 | 34.8 | 18.7 | 8.8 | 13.1 | 1.25 |
| Butterworth, Phase 5 params | 0.763 | 0.8 | -1.94 | 13.9 | 0.45 | 30.5 | 16.6 | 5.4 | 8.2 | 1.58 |
| Butterworth, re-tuned on the same sim logs | 0.764 | 0.7 | -1.96 | 14.0 | 0.46 | 30.3 | 16.2 | 4.9 | 8.5 | 1.86 |
| learned, command history only | 0.779 | 0.3 | -1.75 | 16.5 | 0.46 | 35.0 | 18.5 | 4.9 | 5.8 | 2.12 |
| learned, decoder probs only | 0.753 | 0.3 | -1.90 | 24.8 | 0.59 | 41.0 | 16.2 | 4.4 | 6.1 | 1.04 |
| learned, probs + command (deployed) | 0.790 | 0.4 | -1.79 | 15.5 | 0.43 | 34.6 | 19.1 | 4.9 | 6.5 | 1.81 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.027 | [-0.006, +0.064] |  |
| learned - reduced | correct direction % | +0.272 | [-4.269, +4.984] |  |
| learned - reduced | direction precision | -0.125 | [-0.262, -0.013] | ✗ |
| learned - reduced | moving during cue % | +3.436 | [-3.975, +10.858] |  |
| learned - reduced | wrong direction % | +3.164 | [-1.996, +8.721] |  |
| learned - reduced | latency s | +0.056 | [-0.582, +0.907] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.233, +0.333] |  |
| learned - reduced | RMS jerk | +3.842 | [-2.121, +9.972] |  |
| learned - raw | tracking NRMSE | -0.018 | [-0.060, +0.025] |  |
| learned - raw | correct direction % | -3.488 | [-9.713, +2.340] |  |
| learned - raw | direction precision | +0.022 | [-0.106, +0.165] |  |
| learned - raw | moving during cue % | -5.182 | [-12.308, +1.791] |  |
| learned - raw | wrong direction % | -1.695 | [-5.871, +3.196] |  |
| learned - raw | latency s | +0.817 | [+0.578, +0.990] | ✗ |
| learned - raw | false starts / trial | -0.267 | [-0.567, +0.033] |  |
| learned - raw | RMS jerk | -72.159 | [-84.926, -59.116] | ✓ |
| reduced - raw | tracking NRMSE | -0.045 | [-0.075, -0.016] | ✓ |
| reduced - raw | correct direction % | -3.760 | [-7.304, -0.355] | ✗ |
| reduced - raw | direction precision | +0.109 | [+0.015, +0.233] | ✓ |
| reduced - raw | moving during cue % | -8.619 | [-13.578, -3.784] | ✗ |
| reduced - raw | wrong direction % | -4.859 | [-8.095, -1.435] | ✓ |
| reduced - raw | latency s | +0.835 | [+0.165, +1.330] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.600, -0.100] | ✓ |
| reduced - raw | RMS jerk | -76.001 | [-88.235, -63.198] | ✓ |

One subject (S023), two held-out runs, simulation only.
