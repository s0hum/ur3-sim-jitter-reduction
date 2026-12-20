# Fair comparison and trial-level statistics - S096 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 145.3 | -3.24 | 28.9 | 0.40 | 67.1 | 38.2 | 18.2 | 24.8 | 0.38 |
| Butterworth, Phase 5 params | 0.879 | 1.9 | -2.48 | 25.9 | 0.41 | 59.0 | 33.0 | 16.3 | 17.2 | 0.24 |
| Butterworth, re-tuned on the same sim logs | 0.884 | 1.6 | -2.22 | 28.2 | 0.42 | 61.2 | 33.0 | 16.8 | 16.9 | 0.46 |
| learned, command history only | 0.804 | 0.4 | -2.05 | 18.9 | 0.38 | 41.9 | 23.0 | 7.0 | 7.2 | 0.82 |
| learned, decoder probs only | 0.934 | 0.4 | -2.25 | 32.7 | 0.39 | 78.7 | 46.0 | 8.9 | 7.4 | 0.80 |
| learned, probs + command (deployed) | 0.928 | 0.4 | -2.14 | 34.1 | 0.41 | 75.4 | 41.3 | 8.9 | 8.3 | 0.33 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.022 | [-0.114, +0.069] |  |
| learned - reduced | correct direction % | -0.675 | [-11.144, +10.367] |  |
| learned - reduced | direction precision | -0.015 | [-0.157, +0.117] |  |
| learned - reduced | moving during cue % | +4.046 | [-8.843, +16.432] |  |
| learned - reduced | wrong direction % | +4.721 | [-4.910, +15.049] |  |
| learned - reduced | latency s | +0.081 | [-0.614, +0.744] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.733, +0.033] |  |
| learned - reduced | RMS jerk | +2.340 | [-5.812, +10.581] |  |
| learned - raw | tracking NRMSE | -0.109 | [-0.194, -0.028] | ✓ |
| learned - raw | correct direction % | -2.307 | [-13.679, +10.067] |  |
| learned - raw | direction precision | +0.031 | [-0.103, +0.166] |  |
| learned - raw | moving during cue % | -6.215 | [-17.387, +4.905] |  |
| learned - raw | wrong direction % | -3.908 | [-13.291, +6.073] |  |
| learned - raw | latency s | +0.509 | [-0.161, +1.243] |  |
| learned - raw | false starts / trial | -0.700 | [-1.067, -0.300] | ✓ |
| learned - raw | RMS jerk | -104.344 | [-123.060, -87.125] | ✓ |
| reduced - raw | tracking NRMSE | -0.087 | [-0.134, -0.043] | ✓ |
| reduced - raw | correct direction % | -1.632 | [-7.471, +4.209] |  |
| reduced - raw | direction precision | +0.033 | [-0.054, +0.123] |  |
| reduced - raw | moving during cue % | -10.261 | [-18.311, -2.629] | ✗ |
| reduced - raw | wrong direction % | -8.629 | [-15.799, -1.348] | ✓ |
| reduced - raw | latency s | +0.595 | [+0.291, +0.913] | ✗ |
| reduced - raw | false starts / trial | -0.367 | [-0.800, +0.067] |  |
| reduced - raw | RMS jerk | -106.685 | [-127.149, -87.139] | ✓ |

One subject (S096), two held-out runs, simulation only.
