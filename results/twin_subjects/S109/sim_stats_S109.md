# Fair comparison and trial-level statistics - S109 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 156.4 | -2.83 | 42.9 | 0.60 | 70.5 | 27.6 | 13.7 | 32.5 | 0.62 |
| Butterworth, Phase 5 params | 0.849 | 2.0 | -2.52 | 37.6 | 0.61 | 61.3 | 23.7 | 17.6 | 18.9 | 0.86 |
| Butterworth, re-tuned on the same sim logs | 0.838 | 0.4 | -2.14 | 33.8 | 0.61 | 56.5 | 22.7 | 11.7 | 14.1 | 1.10 |
| learned, command history only | 0.692 | 0.1 | -1.87 | 11.0 | 0.89 | 12.4 | 1.4 | 0.0 | 0.0 | 2.12 |
| learned, decoder probs only | 0.716 | 0.1 | -2.01 | 30.1 | 0.68 | 39.2 | 9.1 | 2.0 | 4.1 | 2.21 |
| learned, probs + command (deployed) | 0.704 | 0.2 | -2.05 | 37.5 | 0.80 | 45.6 | 8.1 | 5.4 | 5.3 | 1.52 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.201 | [-0.288, -0.112] | ✓ |
| learned - reduced | correct direction % | -1.808 | [-12.958, +10.444] |  |
| learned - reduced | direction precision | +0.192 | [+0.052, +0.343] | ✓ |
| learned - reduced | moving during cue % | -17.356 | [-28.329, -6.065] | ✗ |
| learned - reduced | wrong direction % | -15.548 | [-25.563, -5.788] | ✓ |
| learned - reduced | latency s | +0.181 | [-0.226, +0.624] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.567, -0.100] | ✓ |
| learned - reduced | RMS jerk | -6.739 | [-14.570, +1.162] |  |
| learned - raw | tracking NRMSE | -0.204 | [-0.298, -0.113] | ✓ |
| learned - raw | correct direction % | -12.785 | [-24.777, -0.017] | ✗ |
| learned - raw | direction precision | +0.199 | [+0.042, +0.361] | ✓ |
| learned - raw | moving during cue % | -32.377 | [-45.009, -19.852] | ✗ |
| learned - raw | wrong direction % | -19.591 | [-30.807, -9.121] | ✓ |
| learned - raw | latency s | +0.477 | [-0.039, +0.911] |  |
| learned - raw | false starts / trial | -0.567 | [-0.900, -0.233] | ✓ |
| learned - raw | RMS jerk | -130.308 | [-144.695, -116.265] | ✓ |
| reduced - raw | tracking NRMSE | -0.003 | [-0.043, +0.039] |  |
| reduced - raw | correct direction % | -10.977 | [-17.288, -4.409] | ✗ |
| reduced - raw | direction precision | -0.003 | [-0.083, +0.081] |  |
| reduced - raw | moving during cue % | -15.021 | [-22.773, -7.499] | ✗ |
| reduced - raw | wrong direction % | -4.043 | [-9.717, +1.747] |  |
| reduced - raw | latency s | +0.768 | [+0.513, +1.043] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.633, +0.167] |  |
| reduced - raw | RMS jerk | -123.569 | [-137.938, -109.227] | ✓ |

One subject (S109), two held-out runs, simulation only.
