# Fair comparison and trial-level statistics - S013 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.907 | 153.0 | -2.91 | 31.5 | 0.49 | 64.0 | 32.5 | 10.2 | 36.6 | 1.31 |
| Butterworth, Phase 5 params | 0.809 | 1.2 | -2.22 | 29.6 | 0.53 | 55.3 | 25.7 | 17.1 | 22.8 | 1.34 |
| Butterworth, re-tuned on the same sim logs | 0.809 | 1.2 | -2.22 | 29.6 | 0.53 | 55.3 | 25.7 | 17.1 | 22.8 | 1.34 |
| learned, command history only | 0.778 | 0.5 | -2.07 | 26.1 | 0.53 | 46.6 | 20.5 | 13.2 | 12.1 | 1.71 |
| learned, decoder probs only | 0.904 | 0.5 | -2.04 | 22.6 | 0.39 | 60.2 | 37.6 | 7.3 | 10.9 | 0.94 |
| learned, probs + command (deployed) | 0.850 | 0.5 | -2.13 | 30.1 | 0.52 | 57.4 | 27.4 | 13.2 | 11.6 | 2.16 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.023 | [-0.051, +0.093] |  |
| learned - reduced | correct direction % | -6.756 | [-15.331, +1.451] |  |
| learned - reduced | direction precision | -0.218 | [-0.401, -0.043] | ✗ |
| learned - reduced | moving during cue % | -2.132 | [-12.295, +8.537] |  |
| learned - reduced | wrong direction % | +4.624 | [-5.733, +15.038] |  |
| learned - reduced | latency s | -0.055 | [-0.719, +0.572] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.233, +0.333] |  |
| learned - reduced | RMS jerk | +1.919 | [-4.987, +8.648] |  |
| learned - raw | tracking NRMSE | -0.073 | [-0.132, -0.017] | ✓ |
| learned - raw | correct direction % | -10.689 | [-18.375, -3.230] | ✗ |
| learned - raw | direction precision | -0.105 | [-0.238, +0.025] |  |
| learned - raw | moving during cue % | -17.167 | [-25.011, -8.277] | ✗ |
| learned - raw | wrong direction % | -6.478 | [-15.461, +2.768] |  |
| learned - raw | latency s | +0.507 | [-0.242, +1.168] |  |
| learned - raw | false starts / trial | +0.167 | [-0.200, +0.533] |  |
| learned - raw | RMS jerk | -119.910 | [-135.434, -105.024] | ✓ |
| reduced - raw | tracking NRMSE | -0.095 | [-0.150, -0.042] | ✓ |
| reduced - raw | correct direction % | -3.934 | [-12.090, +3.848] |  |
| reduced - raw | direction precision | +0.114 | [+0.023, +0.211] | ✓ |
| reduced - raw | moving during cue % | -15.035 | [-25.523, -5.351] | ✗ |
| reduced - raw | wrong direction % | -11.102 | [-17.455, -4.737] | ✓ |
| reduced - raw | latency s | +0.528 | [+0.113, +0.882] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.300, +0.533] |  |
| reduced - raw | RMS jerk | -121.829 | [-137.475, -105.768] | ✓ |

One subject (S013), two held-out runs, simulation only.
