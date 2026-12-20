# Fair comparison and trial-level statistics - S094 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.764 | 101.4 | -2.19 | 30.5 | 0.55 | 49.2 | 18.7 | 2.4 | 14.8 | 1.75 |
| Butterworth, Phase 5 params | 0.755 | 1.3 | -2.03 | 25.6 | 0.56 | 40.3 | 14.7 | 3.4 | 9.7 | 2.32 |
| Butterworth, re-tuned on the same sim logs | 0.755 | 1.3 | -2.03 | 25.6 | 0.56 | 40.3 | 14.7 | 3.4 | 9.7 | 2.32 |
| learned, command history only | 0.769 | 0.3 | -1.76 | 18.2 | 0.51 | 32.0 | 13.8 | 5.4 | 7.5 | 2.50 |
| learned, decoder probs only | 0.673 | 0.3 | -2.02 | 53.3 | 0.82 | 64.9 | 11.6 | 5.4 | 8.5 | 0.88 |
| learned, probs + command (deployed) | 0.749 | 0.3 | -1.94 | 32.9 | 0.74 | 44.2 | 11.3 | 4.9 | 8.7 | 1.39 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.041 | [-0.110, +0.018] |  |
| learned - reduced | correct direction % | +13.783 | [+3.038, +25.929] | ✓ |
| learned - reduced | direction precision | +0.161 | [-0.009, +0.344] |  |
| learned - reduced | moving during cue % | +10.985 | [+0.845, +22.081] | ✓ |
| learned - reduced | wrong direction % | -2.798 | [-9.850, +3.775] |  |
| learned - reduced | latency s | +0.353 | [+0.283, +0.424] | ✗ |
| learned - reduced | false starts / trial | -0.067 | [-0.300, +0.133] |  |
| learned - reduced | RMS jerk | +6.209 | [+0.099, +12.564] | ✗ |
| learned - raw | tracking NRMSE | -0.059 | [-0.141, +0.012] |  |
| learned - raw | correct direction % | +4.431 | [-8.022, +18.142] |  |
| learned - raw | direction precision | +0.141 | [-0.011, +0.307] |  |
| learned - raw | moving during cue % | -6.231 | [-17.834, +6.581] |  |
| learned - raw | wrong direction % | -10.662 | [-20.030, -2.491] | ✓ |
| learned - raw | latency s | +0.526 | [+0.014, +0.882] | ✗ |
| learned - raw | false starts / trial | +0.133 | [-0.067, +0.333] |  |
| learned - raw | RMS jerk | -73.799 | [-91.906, -54.989] | ✓ |
| reduced - raw | tracking NRMSE | -0.018 | [-0.046, +0.009] |  |
| reduced - raw | correct direction % | -9.352 | [-12.373, -6.536] | ✗ |
| reduced - raw | direction precision | -0.023 | [-0.077, +0.025] |  |
| reduced - raw | moving during cue % | -17.216 | [-21.903, -12.639] | ✗ |
| reduced - raw | wrong direction % | -7.864 | [-12.357, -3.829] | ✓ |
| reduced - raw | latency s | +0.615 | [+0.460, +0.870] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [+0.000, +0.433] |  |
| reduced - raw | RMS jerk | -80.008 | [-96.859, -63.293] | ✓ |

One subject (S094), two held-out runs, simulation only.
