# Fair comparison and trial-level statistics - S029 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.783 | 97.4 | -2.73 | 28.6 | 0.63 | 41.5 | 13.0 | 4.7 | 12.5 | 2.00 |
| Butterworth, Phase 5 params | 0.769 | 1.3 | -1.97 | 24.5 | 0.61 | 35.2 | 10.8 | 7.1 | 9.4 | 2.32 |
| Butterworth, re-tuned on the same sim logs | 0.773 | 2.2 | -2.04 | 25.4 | 0.61 | 37.0 | 11.6 | 7.6 | 11.1 | 2.25 |
| learned, command history only | 0.702 | 0.1 | -2.04 | 6.6 | 0.41 | 9.4 | 2.9 | 2.4 | 3.1 | 3.38 |
| learned, decoder probs only | 0.702 | 0.1 | -2.12 | 22.6 | 0.71 | 27.2 | 4.6 | 2.4 | 3.8 | 2.16 |
| learned, probs + command (deployed) | 0.713 | 0.2 | -2.10 | 22.7 | 0.62 | 29.8 | 7.1 | 2.8 | 3.8 | 2.12 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.077 | [-0.139, -0.013] | ✓ |
| learned - reduced | correct direction % | -1.294 | [-8.089, +6.006] |  |
| learned - reduced | direction precision | +0.008 | [-0.115, +0.135] |  |
| learned - reduced | moving during cue % | -5.013 | [-14.372, +4.557] |  |
| learned - reduced | wrong direction % | -3.719 | [-10.381, +2.552] |  |
| learned - reduced | latency s | +0.219 | [-0.434, +0.856] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.533, -0.067] | ✓ |
| learned - reduced | RMS jerk | -12.662 | [-20.155, -5.586] | ✓ |
| learned - raw | tracking NRMSE | -0.084 | [-0.149, -0.018] | ✓ |
| learned - raw | correct direction % | -6.175 | [-13.807, +1.715] |  |
| learned - raw | direction precision | +0.012 | [-0.110, +0.141] |  |
| learned - raw | moving during cue % | -12.170 | [-23.354, -1.346] | ✗ |
| learned - raw | wrong direction % | -5.995 | [-13.658, +0.882] |  |
| learned - raw | latency s | +0.481 | [-0.086, +0.956] |  |
| learned - raw | false starts / trial | -0.100 | [-0.300, +0.100] |  |
| learned - raw | RMS jerk | -74.438 | [-91.765, -57.410] | ✓ |
| reduced - raw | tracking NRMSE | -0.007 | [-0.024, +0.009] |  |
| reduced - raw | correct direction % | -4.881 | [-6.972, -2.819] | ✗ |
| reduced - raw | direction precision | -0.005 | [-0.030, +0.022] |  |
| reduced - raw | moving during cue % | -7.156 | [-10.209, -4.349] | ✗ |
| reduced - raw | wrong direction % | -2.276 | [-4.287, -0.510] | ✓ |
| reduced - raw | latency s | +0.338 | [+0.051, +0.562] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [+0.033, +0.367] | ✗ |
| reduced - raw | RMS jerk | -61.777 | [-79.191, -45.027] | ✓ |

One subject (S029), two held-out runs, simulation only.
