# Fair comparison and trial-level statistics - S067 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 74.9 | -2.74 | 1.9 | 0.25 | 11.4 | 9.5 | 4.9 | 6.8 | 2.50 |
| Butterworth, Phase 5 params | 0.731 | 0.2 | -1.74 | 1.9 | 0.35 | 8.5 | 6.5 | 1.5 | 1.5 | 0.07 |
| Butterworth, re-tuned on the same sim logs | 0.747 | 0.6 | -1.89 | 1.6 | 0.25 | 9.5 | 7.8 | 3.4 | 2.4 | 0.00 |
| learned, command history only | 0.711 | 0.0 | -2.34 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.733 | 0.0 | -2.28 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.749 | 0.1 | -2.23 | 0.0 | 0.00 | 1.4 | 1.4 | 1.0 | 0.0 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.011 | [-0.015, +0.038] |  |
| learned - reduced | correct direction % | -4.246 | [-10.842, +0.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -6.850 | [-14.092, -1.433] | ✗ |
| learned - reduced | wrong direction % | -2.603 | [-6.527, +0.000] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.067 | [-0.167, +0.000] |  |
| learned - reduced | RMS jerk | -3.472 | [-7.847, +0.350] |  |
| learned - raw | tracking NRMSE | -0.046 | [-0.090, -0.004] | ✓ |
| learned - raw | correct direction % | -1.870 | [-4.759, +0.000] |  |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -10.094 | [-17.235, -4.143] | ✗ |
| learned - raw | wrong direction % | -8.224 | [-15.193, -2.701] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.300 | [-0.500, -0.133] | ✓ |
| learned - raw | RMS jerk | -42.355 | [-62.753, -24.068] | ✓ |
| reduced - raw | tracking NRMSE | -0.056 | [-0.092, -0.025] | ✓ |
| reduced - raw | correct direction % | +2.377 | [-0.957, +7.965] |  |
| reduced - raw | direction precision | +0.300 | [+0.000, +0.700] |  |
| reduced - raw | moving during cue % | -3.244 | [-9.557, +2.587] |  |
| reduced - raw | wrong direction % | -5.621 | [-11.490, -0.418] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.233 | [-0.433, -0.033] | ✓ |
| reduced - raw | RMS jerk | -38.883 | [-58.411, -21.601] | ✓ |

One subject (S067), two held-out runs, simulation only.
