# Fair comparison and trial-level statistics - S079 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 107.1 | -2.59 | 17.3 | 0.32 | 45.2 | 27.9 | 7.5 | 16.0 | 1.43 |
| Butterworth, Phase 5 params | 0.793 | 0.8 | -2.08 | 16.7 | 0.31 | 41.8 | 25.0 | 7.9 | 12.4 | 1.73 |
| Butterworth, re-tuned on the same sim logs | 0.793 | 0.8 | -2.08 | 16.7 | 0.31 | 41.8 | 25.0 | 7.9 | 12.4 | 1.73 |
| learned, command history only | 0.695 | 0.3 | -2.12 | 6.8 | 0.50 | 10.4 | 3.6 | 2.3 | 1.4 | 2.57 |
| learned, decoder probs only | 0.668 | 0.4 | -2.11 | 22.3 | 0.74 | 27.2 | 4.9 | 5.1 | 2.6 | 1.32 |
| learned, probs + command (deployed) | 0.673 | 0.4 | -2.14 | 26.1 | 0.72 | 35.1 | 8.9 | 7.5 | 6.0 | 1.15 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.138 | [-0.202, -0.074] | ✓ |
| learned - reduced | correct direction % | +10.016 | [+0.564, +19.794] | ✓ |
| learned - reduced | direction precision | +0.239 | [-0.020, +0.493] |  |
| learned - reduced | moving during cue % | -4.418 | [-17.389, +9.126] |  |
| learned - reduced | wrong direction % | -14.435 | [-24.673, -4.701] | ✓ |
| learned - reduced | latency s | -0.262 | [-1.278, +0.716] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.400, +0.133] |  |
| learned - reduced | RMS jerk | -5.018 | [-12.626, +2.028] |  |
| learned - raw | tracking NRMSE | -0.188 | [-0.256, -0.120] | ✓ |
| learned - raw | correct direction % | +7.006 | [-3.226, +17.705] |  |
| learned - raw | direction precision | +0.306 | [+0.058, +0.545] | ✓ |
| learned - raw | moving during cue % | -14.825 | [-29.624, +0.138] |  |
| learned - raw | wrong direction % | -21.830 | [-33.332, -10.610] | ✓ |
| learned - raw | latency s | -0.550 | [-1.290, +0.100] |  |
| learned - raw | false starts / trial | -0.067 | [-0.300, +0.167] |  |
| learned - raw | RMS jerk | -76.985 | [-96.900, -56.325] | ✓ |
| reduced - raw | tracking NRMSE | -0.050 | [-0.072, -0.029] | ✓ |
| reduced - raw | correct direction % | -3.011 | [-6.130, -0.011] | ✗ |
| reduced - raw | direction precision | +0.000 | [-0.073, +0.092] |  |
| reduced - raw | moving during cue % | -10.406 | [-15.439, -5.727] | ✗ |
| reduced - raw | wrong direction % | -7.395 | [-10.988, -4.025] | ✓ |
| reduced - raw | latency s | +0.387 | [-0.295, +0.963] |  |
| reduced - raw | false starts / trial | +0.067 | [-0.233, +0.400] |  |
| reduced - raw | RMS jerk | -71.967 | [-91.998, -51.875] | ✓ |

One subject (S079), two held-out runs, simulation only.
