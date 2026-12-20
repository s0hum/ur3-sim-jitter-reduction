# Fair comparison and trial-level statistics - S027 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 150.6 | -2.71 | 20.4 | 0.34 | 59.0 | 38.7 | 18.0 | 26.9 | 0.75 |
| Butterworth, Phase 5 params | 0.919 | 0.4 | -2.35 | 19.2 | 0.36 | 52.3 | 33.1 | 14.6 | 12.1 | 1.10 |
| Butterworth, re-tuned on the same sim logs | 0.941 | 1.2 | -2.32 | 17.4 | 0.34 | 50.5 | 33.1 | 21.5 | 15.3 | 0.68 |
| learned, command history only | 0.749 | 1.9 | -1.60 | 0.0 | 0.01 | 5.7 | 5.7 | 2.0 | 0.0 | 0.00 |
| learned, decoder probs only | 0.841 | 4.5 | -1.97 | 5.7 | 0.23 | 24.6 | 18.9 | 6.8 | 5.6 | 1.82 |
| learned, probs + command (deployed) | 0.940 | 5.8 | -2.30 | 8.8 | 0.20 | 44.7 | 35.9 | 14.1 | 11.6 | 1.41 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.154 | [-0.263, -0.045] | ✓ |
| learned - reduced | correct direction % | -9.403 | [-20.175, +1.605] |  |
| learned - reduced | direction precision | -0.311 | [-0.627, +0.017] |  |
| learned - reduced | moving during cue % | -27.149 | [-42.068, -11.712] | ✗ |
| learned - reduced | wrong direction % | -17.746 | [-32.658, -2.191] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.200, +0.500] |  |
| learned - reduced | RMS jerk | -1.844 | [-12.687, +8.897] |  |
| learned - raw | tracking NRMSE | -0.241 | [-0.327, -0.152] | ✓ |
| learned - raw | correct direction % | -14.454 | [-23.934, -4.377] | ✗ |
| learned - raw | direction precision | -0.233 | [-0.485, +0.022] |  |
| learned - raw | moving during cue % | -39.981 | [-55.140, -23.945] | ✗ |
| learned - raw | wrong direction % | -25.527 | [-39.551, -10.887] | ✓ |
| learned - raw | latency s | -1.873 | [-2.120, -1.520] | ✓ |
| learned - raw | false starts / trial | -0.700 | [-1.100, -0.300] | ✓ |
| learned - raw | RMS jerk | -121.261 | [-138.856, -102.358] | ✓ |
| reduced - raw | tracking NRMSE | -0.086 | [-0.167, -0.009] | ✓ |
| reduced - raw | correct direction % | -5.051 | [-11.426, +1.180] |  |
| reduced - raw | direction precision | +0.062 | [-0.076, +0.199] |  |
| reduced - raw | moving during cue % | -12.832 | [-23.508, -1.840] | ✗ |
| reduced - raw | wrong direction % | -7.781 | [-17.549, +2.310] |  |
| reduced - raw | latency s | +0.973 | [-0.329, +2.076] |  |
| reduced - raw | false starts / trial | -0.833 | [-1.267, -0.433] | ✓ |
| reduced - raw | RMS jerk | -119.417 | [-136.032, -102.860] | ✓ |

One subject (S027), two held-out runs, simulation only.
