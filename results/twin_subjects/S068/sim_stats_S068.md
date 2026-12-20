# Fair comparison and trial-level statistics - S068 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.888 | 113.4 | -2.62 | 24.3 | 0.52 | 47.8 | 23.5 | 4.9 | 15.3 | 1.88 |
| Butterworth, Phase 5 params | 0.867 | 2.5 | -2.25 | 21.3 | 0.51 | 42.4 | 21.1 | 8.8 | 11.4 | 2.12 |
| Butterworth, re-tuned on the same sim logs | 0.867 | 2.5 | -2.25 | 21.3 | 0.51 | 42.4 | 21.1 | 8.8 | 11.4 | 2.12 |
| learned, command history only | 1.031 | 10.1 | -2.60 | 34.8 | 0.41 | 84.5 | 49.7 | 30.2 | 27.9 | 0.95 |
| learned, decoder probs only | 0.738 | 4.7 | -2.00 | 21.2 | 0.56 | 34.4 | 13.2 | 0.5 | 7.8 | 1.89 |
| learned, probs + command (deployed) | 0.754 | 6.1 | -2.15 | 21.6 | 0.55 | 36.7 | 15.1 | 2.4 | 9.5 | 1.79 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.086 | [-0.160, -0.009] | ✓ |
| learned - reduced | correct direction % | -2.474 | [-9.133, +3.346] |  |
| learned - reduced | direction precision | -0.027 | [-0.145, +0.082] |  |
| learned - reduced | moving during cue % | -6.838 | [-14.872, +1.290] |  |
| learned - reduced | wrong direction % | -4.363 | [-12.157, +3.109] |  |
| learned - reduced | latency s | -0.433 | [-0.662, -0.185] | ✓ |
| learned - reduced | false starts / trial | -0.200 | [-0.433, +0.000] |  |
| learned - reduced | RMS jerk | -7.868 | [-14.394, -1.843] | ✓ |
| learned - raw | tracking NRMSE | -0.106 | [-0.180, -0.031] | ✓ |
| learned - raw | correct direction % | -5.660 | [-12.626, +0.769] |  |
| learned - raw | direction precision | -0.022 | [-0.136, +0.083] |  |
| learned - raw | moving during cue % | -14.241 | [-22.845, -5.709] | ✗ |
| learned - raw | wrong direction % | -8.580 | [-16.869, -0.690] | ✓ |
| learned - raw | latency s | +0.055 | [-0.189, +0.328] |  |
| learned - raw | false starts / trial | -0.100 | [-0.300, +0.100] |  |
| learned - raw | RMS jerk | -89.323 | [-105.261, -73.510] | ✓ |
| reduced - raw | tracking NRMSE | -0.020 | [-0.043, +0.003] |  |
| reduced - raw | correct direction % | -3.186 | [-5.769, -0.462] | ✗ |
| reduced - raw | direction precision | +0.005 | [-0.015, +0.033] |  |
| reduced - raw | moving during cue % | -7.403 | [-10.893, -3.739] | ✗ |
| reduced - raw | wrong direction % | -4.217 | [-6.651, -1.912] | ✓ |
| reduced - raw | latency s | +0.463 | [+0.374, +0.563] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.133, +0.333] |  |
| reduced - raw | RMS jerk | -81.455 | [-99.401, -63.645] | ✓ |

One subject (S068), two held-out runs, simulation only.
