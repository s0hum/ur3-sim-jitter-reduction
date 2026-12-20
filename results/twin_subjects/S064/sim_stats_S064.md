# Fair comparison and trial-level statistics - S064 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.920 | 134.3 | -2.55 | 34.8 | 0.50 | 69.0 | 34.3 | 12.7 | 25.2 | 1.00 |
| Butterworth, Phase 5 params | 0.869 | 1.7 | -2.20 | 32.7 | 0.51 | 62.5 | 29.7 | 13.7 | 17.9 | 1.20 |
| Butterworth, re-tuned on the same sim logs | 0.885 | 1.5 | -2.15 | 32.3 | 0.51 | 61.1 | 28.7 | 11.2 | 17.5 | 1.59 |
| learned, command history only | 0.754 | 0.6 | -1.81 | 19.2 | 0.52 | 30.7 | 11.5 | 4.4 | 6.3 | 2.38 |
| learned, decoder probs only | 0.744 | 0.5 | -1.87 | 28.9 | 0.72 | 38.9 | 10.1 | 5.9 | 4.1 | 0.48 |
| learned, probs + command (deployed) | 0.765 | 0.7 | -2.15 | 27.3 | 0.55 | 44.2 | 16.8 | 6.8 | 6.5 | 0.42 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.136 | [-0.202, -0.073] | ✓ |
| learned - reduced | correct direction % | -6.538 | [-16.955, +3.772] |  |
| learned - reduced | direction precision | +0.114 | [-0.049, +0.273] |  |
| learned - reduced | moving during cue % | -18.358 | [-29.730, -7.421] | ✗ |
| learned - reduced | wrong direction % | -11.820 | [-19.168, -4.763] | ✓ |
| learned - reduced | latency s | -0.163 | [-0.912, +0.559] |  |
| learned - reduced | false starts / trial | -0.567 | [-0.867, -0.267] | ✓ |
| learned - reduced | RMS jerk | -9.433 | [-15.189, -4.435] | ✓ |
| learned - raw | tracking NRMSE | -0.200 | [-0.285, -0.114] | ✓ |
| learned - raw | correct direction % | -12.289 | [-24.433, -0.261] | ✗ |
| learned - raw | direction precision | +0.174 | [+0.003, +0.343] | ✓ |
| learned - raw | moving during cue % | -36.460 | [-48.009, -25.357] | ✗ |
| learned - raw | wrong direction % | -24.170 | [-35.130, -13.467] | ✓ |
| learned - raw | latency s | +0.273 | [-0.435, +0.960] |  |
| learned - raw | false starts / trial | -0.467 | [-0.767, -0.167] | ✓ |
| learned - raw | RMS jerk | -109.857 | [-124.684, -95.009] | ✓ |
| reduced - raw | tracking NRMSE | -0.065 | [-0.104, -0.025] | ✓ |
| reduced - raw | correct direction % | -5.751 | [-10.228, -1.195] | ✗ |
| reduced - raw | direction precision | +0.047 | [-0.022, +0.122] |  |
| reduced - raw | moving during cue % | -18.102 | [-24.118, -12.119] | ✗ |
| reduced - raw | wrong direction % | -12.351 | [-18.571, -6.403] | ✓ |
| reduced - raw | latency s | +0.529 | [+0.308, +0.743] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.267, +0.433] |  |
| reduced - raw | RMS jerk | -100.424 | [-115.783, -85.162] | ✓ |

One subject (S064), two held-out runs, simulation only.
