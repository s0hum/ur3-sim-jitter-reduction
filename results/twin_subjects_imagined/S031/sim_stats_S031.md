# Fair comparison and trial-level statistics - S031 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 129.0 | -3.02 | 20.8 | 0.38 | 55.5 | 34.7 | 10.7 | 22.5 | 1.87 |
| Butterworth, Phase 5 params | 0.875 | 1.7 | -2.35 | 17.8 | 0.36 | 49.8 | 31.9 | 10.7 | 14.5 | 1.95 |
| Butterworth, re-tuned on the same sim logs | 0.865 | 1.0 | -2.22 | 16.7 | 0.36 | 47.3 | 30.6 | 9.8 | 13.6 | 2.21 |
| learned, command history only | 0.871 | 0.3 | -1.98 | 13.9 | 0.35 | 40.2 | 26.3 | 7.3 | 7.3 | 2.12 |
| learned, decoder probs only | 0.835 | 0.3 | -2.17 | 12.8 | 0.37 | 34.9 | 22.1 | 7.8 | 5.8 | 1.28 |
| learned, probs + command (deployed) | 0.843 | 0.3 | -2.19 | 14.2 | 0.37 | 38.0 | 23.8 | 8.8 | 6.1 | 1.56 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.055 | [-0.106, -0.004] | ✓ |
| learned - reduced | correct direction % | -2.674 | [-7.313, +2.343] |  |
| learned - reduced | direction precision | -0.009 | [-0.126, +0.105] |  |
| learned - reduced | moving during cue % | -13.260 | [-23.321, -2.961] | ✗ |
| learned - reduced | wrong direction % | -10.585 | [-19.435, -1.883] | ✓ |
| learned - reduced | latency s | -0.034 | [-0.789, +0.649] |  |
| learned - reduced | false starts / trial | -0.067 | [-0.400, +0.200] |  |
| learned - reduced | RMS jerk | +1.163 | [-6.643, +8.555] |  |
| learned - raw | tracking NRMSE | -0.097 | [-0.167, -0.022] | ✓ |
| learned - raw | correct direction % | -9.723 | [-15.252, -4.275] | ✗ |
| learned - raw | direction precision | -0.112 | [-0.291, +0.048] |  |
| learned - raw | moving during cue % | -26.800 | [-40.460, -13.433] | ✗ |
| learned - raw | wrong direction % | -17.077 | [-28.632, -5.642] | ✓ |
| learned - raw | latency s | +0.697 | [-0.031, +1.374] |  |
| learned - raw | false starts / trial | -0.100 | [-0.467, +0.233] |  |
| learned - raw | RMS jerk | -98.280 | [-115.846, -80.682] | ✓ |
| reduced - raw | tracking NRMSE | -0.042 | [-0.078, -0.005] | ✓ |
| reduced - raw | correct direction % | -7.048 | [-10.183, -4.147] | ✗ |
| reduced - raw | direction precision | -0.026 | [-0.073, +0.020] |  |
| reduced - raw | moving during cue % | -13.540 | [-18.747, -8.528] | ✗ |
| reduced - raw | wrong direction % | -6.492 | [-10.408, -2.580] | ✓ |
| reduced - raw | latency s | +0.883 | [+0.637, +1.269] | ✗ |
| reduced - raw | false starts / trial | -0.033 | [-0.433, +0.400] |  |
| reduced - raw | RMS jerk | -99.442 | [-115.650, -83.113] | ✓ |

One subject (S031), two held-out runs, simulation only.
