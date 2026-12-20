# Fair comparison and trial-level statistics - S004 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.741 | 99.7 | -2.65 | 34.7 | 0.72 | 47.6 | 12.9 | 2.9 | 14.1 | 1.31 |
| Butterworth, Phase 5 params | 0.729 | 1.3 | -2.01 | 28.6 | 0.71 | 39.4 | 10.8 | 4.4 | 9.0 | 1.68 |
| Butterworth, re-tuned on the same sim logs | 0.729 | 1.3 | -2.01 | 28.6 | 0.71 | 39.4 | 10.8 | 4.4 | 9.0 | 1.68 |
| learned, command history only | 0.716 | 0.2 | -2.06 | 16.6 | 0.47 | 19.9 | 3.3 | 0.5 | 2.7 | 2.16 |
| learned, decoder probs only | 0.762 | 0.3 | -1.96 | 40.0 | 0.66 | 56.5 | 16.5 | 4.9 | 8.7 | 1.25 |
| learned, probs + command (deployed) | 0.777 | 0.4 | -1.92 | 37.2 | 0.63 | 56.7 | 19.5 | 3.9 | 7.3 | 1.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.004 | [-0.076, +0.086] |  |
| learned - reduced | correct direction % | +5.555 | [-6.152, +17.432] |  |
| learned - reduced | direction precision | -0.013 | [-0.206, +0.175] |  |
| learned - reduced | moving during cue % | +10.685 | [-2.640, +24.052] |  |
| learned - reduced | wrong direction % | +5.129 | [-1.961, +12.450] |  |
| learned - reduced | latency s | -0.100 | [-0.595, +0.393] |  |
| learned - reduced | false starts / trial | +0.033 | [-0.167, +0.267] |  |
| learned - reduced | RMS jerk | -4.065 | [-12.274, +4.009] |  |
| learned - raw | tracking NRMSE | -0.001 | [-0.086, +0.086] |  |
| learned - raw | correct direction % | -0.566 | [-13.395, +12.252] |  |
| learned - raw | direction precision | -0.049 | [-0.230, +0.133] |  |
| learned - raw | moving during cue % | +2.505 | [-11.824, +16.767] |  |
| learned - raw | wrong direction % | +3.071 | [-4.426, +10.787] |  |
| learned - raw | latency s | +0.229 | [-0.167, +0.646] |  |
| learned - raw | false starts / trial | +0.100 | [-0.100, +0.333] |  |
| learned - raw | RMS jerk | -77.086 | [-91.056, -63.695] | ✓ |
| reduced - raw | tracking NRMSE | -0.005 | [-0.019, +0.009] |  |
| reduced - raw | correct direction % | -6.121 | [-7.719, -4.519] | ✗ |
| reduced - raw | direction precision | -0.024 | [-0.068, +0.017] |  |
| reduced - raw | moving during cue % | -8.179 | [-10.706, -5.851] | ✗ |
| reduced - raw | wrong direction % | -2.058 | [-3.743, -0.469] | ✓ |
| reduced - raw | latency s | +0.405 | [+0.360, +0.461] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.067, +0.200] |  |
| reduced - raw | RMS jerk | -73.021 | [-84.569, -61.928] | ✓ |

One subject (S004), two held-out runs, simulation only.
