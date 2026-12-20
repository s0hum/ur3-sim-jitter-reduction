# Fair comparison and trial-level statistics - S031 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 125.2 | -2.86 | 28.6 | 0.51 | 57.1 | 28.5 | 5.9 | 21.3 | 1.75 |
| Butterworth, Phase 5 params | 0.807 | 1.6 | -2.05 | 25.2 | 0.53 | 48.7 | 23.5 | 8.8 | 15.0 | 2.07 |
| Butterworth, re-tuned on the same sim logs | 0.807 | 1.6 | -2.05 | 25.2 | 0.53 | 48.7 | 23.5 | 8.8 | 15.0 | 2.07 |
| learned, command history only | 0.723 | 0.1 | -1.67 | 1.8 | 0.50 | 2.8 | 1.1 | 2.0 | 0.0 | 3.30 |
| learned, decoder probs only | 0.717 | 0.3 | -1.69 | 22.3 | 0.69 | 31.7 | 9.4 | 2.4 | 5.3 | 1.85 |
| learned, probs + command (deployed) | 0.749 | 0.3 | -1.92 | 21.2 | 0.58 | 36.2 | 15.0 | 2.4 | 6.5 | 1.78 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.064 | [-0.133, +0.008] |  |
| learned - reduced | correct direction % | -9.715 | [-21.319, +2.419] |  |
| learned - reduced | direction precision | +0.063 | [-0.155, +0.278] |  |
| learned - reduced | moving during cue % | -21.047 | [-32.702, -9.000] | ✗ |
| learned - reduced | wrong direction % | -11.333 | [-20.814, -1.475] | ✓ |
| learned - reduced | latency s | -0.207 | [-0.918, +0.364] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.467, +0.067] |  |
| learned - reduced | RMS jerk | -14.314 | [-22.450, -6.601] | ✓ |
| learned - raw | tracking NRMSE | -0.097 | [-0.176, -0.013] | ✓ |
| learned - raw | correct direction % | -13.353 | [-25.437, -0.545] | ✗ |
| learned - raw | direction precision | +0.100 | [-0.130, +0.328] |  |
| learned - raw | moving during cue % | -30.026 | [-42.280, -17.461] | ✗ |
| learned - raw | wrong direction % | -16.673 | [-26.741, -6.250] | ✓ |
| learned - raw | latency s | +0.191 | [-0.531, +0.731] |  |
| learned - raw | false starts / trial | +0.000 | [-0.267, +0.267] |  |
| learned - raw | RMS jerk | -109.619 | [-122.272, -96.659] | ✓ |
| reduced - raw | tracking NRMSE | -0.033 | [-0.046, -0.018] | ✓ |
| reduced - raw | correct direction % | -3.639 | [-5.199, -2.139] | ✗ |
| reduced - raw | direction precision | +0.002 | [-0.025, +0.030] |  |
| reduced - raw | moving during cue % | -8.979 | [-11.821, -6.067] | ✗ |
| reduced - raw | wrong direction % | -5.341 | [-7.787, -3.080] | ✓ |
| reduced - raw | latency s | +0.404 | [+0.354, +0.466] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [-0.033, +0.433] |  |
| reduced - raw | RMS jerk | -95.305 | [-109.494, -80.507] | ✓ |

One subject (S031), two held-out runs, simulation only.
