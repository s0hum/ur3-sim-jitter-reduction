# Fair comparison and trial-level statistics - S005 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 122.6 | -2.59 | 27.2 | 0.45 | 61.0 | 33.8 | 5.4 | 22.5 | 1.62 |
| Butterworth, Phase 5 params | 0.861 | 1.6 | -2.17 | 23.5 | 0.44 | 52.3 | 28.9 | 8.3 | 15.0 | 1.97 |
| Butterworth, re-tuned on the same sim logs | 0.898 | 2.2 | -2.23 | 21.7 | 0.42 | 51.2 | 29.5 | 8.3 | 14.3 | 2.26 |
| learned, command history only | 0.759 | 0.1 | -1.94 | 11.6 | 0.32 | 20.9 | 9.2 | 4.9 | 4.4 | 2.02 |
| learned, decoder probs only | 0.792 | 0.1 | -2.01 | 23.2 | 0.50 | 45.1 | 21.9 | 6.3 | 4.8 | 1.14 |
| learned, probs + command (deployed) | 0.808 | 0.2 | -2.07 | 26.9 | 0.50 | 50.2 | 23.3 | 4.9 | 5.6 | 1.01 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.069 | [-0.174, +0.032] |  |
| learned - reduced | correct direction % | -6.085 | [-19.182, +8.017] |  |
| learned - reduced | direction precision | -0.043 | [-0.250, +0.160] |  |
| learned - reduced | moving during cue % | -14.235 | [-28.251, +0.184] |  |
| learned - reduced | wrong direction % | -8.150 | [-18.976, +2.885] |  |
| learned - reduced | latency s | +0.273 | [-0.971, +1.247] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.533, -0.067] | ✓ |
| learned - reduced | RMS jerk | -5.159 | [-11.867, +1.166] |  |
| learned - raw | tracking NRMSE | -0.108 | [-0.217, -0.001] | ✓ |
| learned - raw | correct direction % | -9.773 | [-23.372, +4.804] |  |
| learned - raw | direction precision | -0.026 | [-0.235, +0.182] |  |
| learned - raw | moving during cue % | -24.614 | [-39.764, -8.940] | ✗ |
| learned - raw | wrong direction % | -14.841 | [-26.627, -2.992] | ✓ |
| learned - raw | latency s | +0.662 | [-0.530, +1.712] |  |
| learned - raw | false starts / trial | +0.033 | [-0.233, +0.300] |  |
| learned - raw | RMS jerk | -94.304 | [-111.501, -75.933] | ✓ |
| reduced - raw | tracking NRMSE | -0.038 | [-0.059, -0.018] | ✓ |
| reduced - raw | correct direction % | -3.688 | [-5.970, -1.495] | ✗ |
| reduced - raw | direction precision | +0.021 | [-0.027, +0.081] |  |
| reduced - raw | moving during cue % | -10.379 | [-13.663, -7.320] | ✗ |
| reduced - raw | wrong direction % | -6.691 | [-9.151, -4.314] | ✓ |
| reduced - raw | latency s | +0.434 | [+0.199, +0.666] | ✗ |
| reduced - raw | false starts / trial | +0.333 | [+0.067, +0.600] | ✗ |
| reduced - raw | RMS jerk | -89.146 | [-105.336, -72.090] | ✓ |

One subject (S005), two held-out runs, simulation only.
