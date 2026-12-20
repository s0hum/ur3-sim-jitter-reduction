# Fair comparison and trial-level statistics - S086 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.938 | 138.1 | -2.90 | 30.7 | 0.41 | 68.1 | 37.4 | 17.7 | 23.9 | 1.31 |
| Butterworth, Phase 5 params | 0.883 | 1.0 | -2.27 | 26.7 | 0.40 | 61.0 | 34.2 | 15.9 | 14.3 | 1.16 |
| Butterworth, re-tuned on the same sim logs | 0.883 | 1.0 | -2.27 | 26.7 | 0.40 | 61.0 | 34.2 | 15.9 | 14.3 | 1.16 |
| learned, command history only | 0.969 | 9.2 | -2.68 | 28.6 | 0.37 | 73.1 | 44.5 | 31.3 | 26.0 | 1.15 |
| learned, decoder probs only | 1.103 | 7.9 | -2.54 | 34.6 | 0.36 | 95.9 | 61.3 | 14.9 | 15.3 | 0.57 |
| learned, probs + command (deployed) | 1.074 | 9.3 | -2.66 | 40.0 | 0.44 | 91.7 | 51.7 | 20.5 | 23.1 | 1.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.058 | [-0.150, +0.034] |  |
| learned - reduced | correct direction % | -4.521 | [-18.779, +9.994] |  |
| learned - reduced | direction precision | +0.056 | [-0.137, +0.266] |  |
| learned - reduced | moving during cue % | -22.439 | [-38.983, -5.221] | ✗ |
| learned - reduced | wrong direction % | -17.918 | [-32.543, -3.715] | ✓ |
| learned - reduced | latency s | -0.412 | [-1.113, +0.423] |  |
| learned - reduced | false starts / trial | +1.133 | [+0.400, +2.000] | ✗ |
| learned - reduced | RMS jerk | +1.307 | [-9.295, +12.098] |  |
| learned - raw | tracking NRMSE | -0.074 | [-0.154, +0.005] |  |
| learned - raw | correct direction % | -12.198 | [-25.482, +1.800] |  |
| learned - raw | direction precision | -0.022 | [-0.233, +0.189] |  |
| learned - raw | moving during cue % | -29.498 | [-43.077, -15.207] | ✗ |
| learned - raw | wrong direction % | -17.300 | [-27.773, -6.624] | ✓ |
| learned - raw | latency s | +0.938 | [+0.362, +1.598] | ✗ |
| learned - raw | false starts / trial | +0.300 | [-0.500, +1.167] |  |
| learned - raw | RMS jerk | -97.750 | [-109.386, -85.746] | ✓ |
| reduced - raw | tracking NRMSE | -0.016 | [-0.106, +0.067] |  |
| reduced - raw | correct direction % | -7.677 | [-17.320, +3.280] |  |
| reduced - raw | direction precision | -0.039 | [-0.141, +0.074] |  |
| reduced - raw | moving during cue % | -7.059 | [-19.535, +5.378] |  |
| reduced - raw | wrong direction % | +0.618 | [-9.563, +10.111] |  |
| reduced - raw | latency s | +1.184 | [+0.563, +1.639] | ✗ |
| reduced - raw | false starts / trial | -0.833 | [-1.200, -0.467] | ✓ |
| reduced - raw | RMS jerk | -99.057 | [-116.348, -81.988] | ✓ |

One subject (S086), two held-out runs, simulation only.
