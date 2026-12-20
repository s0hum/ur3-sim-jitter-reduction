# Fair comparison and trial-level statistics - S107 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.969 | 144.4 | -3.49 | 16.5 | 0.30 | 54.7 | 38.2 | 13.5 | 27.7 | 1.31 |
| Butterworth, Phase 5 params | 0.895 | 1.1 | -2.81 | 14.5 | 0.30 | 48.1 | 33.6 | 14.5 | 16.2 | 1.89 |
| Butterworth, re-tuned on the same sim logs | 0.875 | 0.4 | -2.13 | 14.0 | 0.32 | 44.7 | 30.7 | 11.7 | 13.4 | 2.26 |
| learned, command history only | 1.114 | 9.5 | -2.65 | 27.1 | 0.30 | 91.2 | 64.1 | 21.5 | 39.1 | 0.56 |
| learned, decoder probs only | 0.779 | 5.4 | -1.98 | 8.8 | 0.42 | 22.5 | 13.7 | 9.8 | 7.2 | 1.88 |
| learned, probs + command (deployed) | 0.749 | 4.9 | -1.82 | 6.1 | 0.49 | 15.7 | 9.5 | 8.4 | 6.9 | 1.77 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.178 | [-0.248, -0.106] | ✓ |
| learned - reduced | correct direction % | -10.022 | [-18.706, -1.974] | ✗ |
| learned - reduced | direction precision | +0.036 | [-0.337, +0.394] |  |
| learned - reduced | moving during cue % | -39.022 | [-51.366, -26.657] | ✗ |
| learned - reduced | wrong direction % | -28.999 | [-38.877, -18.876] | ✓ |
| learned - reduced | latency s | -0.353 | [-1.360, +0.880] |  |
| learned - reduced | false starts / trial | -0.600 | [-0.900, -0.333] | ✓ |
| learned - reduced | RMS jerk | -16.290 | [-24.792, -6.998] | ✓ |
| learned - raw | tracking NRMSE | -0.220 | [-0.284, -0.156] | ✓ |
| learned - raw | correct direction % | -12.305 | [-21.181, -4.419] | ✗ |
| learned - raw | direction precision | -0.008 | [-0.314, +0.291] |  |
| learned - raw | moving during cue % | -44.508 | [-58.198, -31.126] | ✗ |
| learned - raw | wrong direction % | -32.203 | [-43.822, -20.580] | ✓ |
| learned - raw | latency s | -0.060 | [-0.620, +0.505] |  |
| learned - raw | false starts / trial | -0.600 | [-1.000, -0.233] | ✓ |
| learned - raw | RMS jerk | -115.642 | [-132.091, -97.879] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.073, -0.015] | ✓ |
| reduced - raw | correct direction % | -2.282 | [-5.687, +1.264] |  |
| reduced - raw | direction precision | -0.021 | [-0.100, +0.060] |  |
| reduced - raw | moving during cue % | -5.486 | [-11.041, +0.284] |  |
| reduced - raw | wrong direction % | -3.204 | [-8.426, +2.155] |  |
| reduced - raw | latency s | +0.471 | [+0.294, +0.642] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.333, +0.300] |  |
| reduced - raw | RMS jerk | -99.352 | [-116.516, -82.012] | ✓ |

One subject (S107), two held-out runs, simulation only.
