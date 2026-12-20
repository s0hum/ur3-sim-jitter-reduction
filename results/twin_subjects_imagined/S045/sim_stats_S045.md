# Fair comparison and trial-level statistics - S045 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.824 | 96.3 | -2.42 | 14.5 | 0.38 | 32.1 | 17.6 | 6.3 | 9.5 | 1.69 |
| Butterworth, Phase 5 params | 0.781 | 1.3 | -1.89 | 12.7 | 0.43 | 26.3 | 13.6 | 6.8 | 5.8 | 2.01 |
| Butterworth, re-tuned on the same sim logs | 0.767 | 0.7 | -1.84 | 12.3 | 0.45 | 24.7 | 12.4 | 5.4 | 4.4 | 2.15 |
| learned, command history only | 0.768 | 0.9 | -1.89 | 12.1 | 0.47 | 23.6 | 11.6 | 5.4 | 3.9 | 2.30 |
| learned, decoder probs only | 0.879 | 1.2 | -1.99 | 17.4 | 0.36 | 51.7 | 34.2 | 7.3 | 5.3 | 1.82 |
| learned, probs + command (deployed) | 0.856 | 1.4 | -2.02 | 14.6 | 0.36 | 44.4 | 29.8 | 8.3 | 7.8 | 1.82 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.009 | [-0.028, +0.044] |  |
| learned - reduced | correct direction % | +0.460 | [-2.173, +2.931] |  |
| learned - reduced | direction precision | -0.028 | [-0.176, +0.065] |  |
| learned - reduced | moving during cue % | +5.644 | [+1.440, +10.048] | ✓ |
| learned - reduced | wrong direction % | +5.184 | [+1.385, +9.307] | ✗ |
| learned - reduced | latency s | -0.313 | [-0.882, +0.004] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.133, +0.267] |  |
| learned - reduced | RMS jerk | +7.163 | [-0.895, +15.474] |  |
| learned - raw | tracking NRMSE | -0.022 | [-0.069, +0.021] |  |
| learned - raw | correct direction % | -1.152 | [-3.854, +1.332] |  |
| learned - raw | direction precision | +0.038 | [-0.114, +0.156] |  |
| learned - raw | moving during cue % | -0.178 | [-4.660, +4.661] |  |
| learned - raw | wrong direction % | +0.973 | [-3.548, +5.700] |  |
| learned - raw | latency s | -0.106 | [-0.764, +0.402] |  |
| learned - raw | false starts / trial | +0.000 | [-0.167, +0.167] |  |
| learned - raw | RMS jerk | -57.165 | [-75.939, -38.165] | ✓ |
| reduced - raw | tracking NRMSE | -0.031 | [-0.049, -0.015] | ✓ |
| reduced - raw | correct direction % | -1.612 | [-3.644, +0.451] |  |
| reduced - raw | direction precision | +0.111 | [+0.030, +0.213] | ✓ |
| reduced - raw | moving during cue % | -5.823 | [-8.847, -2.849] | ✗ |
| reduced - raw | wrong direction % | -4.211 | [-6.499, -2.155] | ✓ |
| reduced - raw | latency s | +0.402 | [+0.295, +0.502] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.333, +0.200] |  |
| reduced - raw | RMS jerk | -64.327 | [-81.132, -47.832] | ✓ |

One subject (S045), two held-out runs, simulation only.
