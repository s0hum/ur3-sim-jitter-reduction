# Fair comparison and trial-level statistics - S081 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.074 | 190.0 | -2.67 | 34.8 | 0.39 | 89.3 | 54.5 | 8.3 | 51.6 | 0.38 |
| Butterworth, Phase 5 params | 0.996 | 1.2 | -2.41 | 32.4 | 0.40 | 80.4 | 48.0 | 16.6 | 27.4 | 0.83 |
| Butterworth, re-tuned on the same sim logs | 0.944 | 1.4 | -2.37 | 31.8 | 0.43 | 73.7 | 41.8 | 20.5 | 27.6 | 1.00 |
| learned, command history only | 0.839 | 0.4 | -2.08 | 14.5 | 0.32 | 43.3 | 28.8 | 13.2 | 9.0 | 0.69 |
| learned, decoder probs only | 0.952 | 0.4 | -2.45 | 19.5 | 0.31 | 62.0 | 42.5 | 10.7 | 9.5 | 0.64 |
| learned, probs + command (deployed) | 0.956 | 0.5 | -2.12 | 26.0 | 0.34 | 76.5 | 50.5 | 13.7 | 12.8 | 0.23 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.120 | [-0.217, -0.029] | ✓ |
| learned - reduced | correct direction % | -2.467 | [-16.373, +12.418] |  |
| learned - reduced | direction precision | -0.091 | [-0.342, +0.150] |  |
| learned - reduced | moving during cue % | -9.910 | [-28.800, +9.226] |  |
| learned - reduced | wrong direction % | -7.443 | [-24.749, +10.219] |  |
| learned - reduced | latency s | -1.071 | [-2.066, +0.006] |  |
| learned - reduced | false starts / trial | +0.533 | [+0.300, +0.800] | ✗ |
| learned - reduced | RMS jerk | -2.290 | [-10.651, +6.197] |  |
| learned - raw | tracking NRMSE | -0.216 | [-0.311, -0.119] | ✓ |
| learned - raw | correct direction % | -16.527 | [-30.187, -1.722] | ✗ |
| learned - raw | direction precision | -0.128 | [-0.336, +0.096] |  |
| learned - raw | moving during cue % | -41.741 | [-54.067, -29.677] | ✗ |
| learned - raw | wrong direction % | -25.213 | [-40.544, -10.298] | ✓ |
| learned - raw | latency s | +0.038 | [-0.523, +0.453] |  |
| learned - raw | false starts / trial | +0.400 | [-0.067, +0.833] |  |
| learned - raw | RMS jerk | -156.978 | [-174.015, -138.913] | ✓ |
| reduced - raw | tracking NRMSE | -0.095 | [-0.181, -0.013] | ✓ |
| reduced - raw | correct direction % | -14.060 | [-24.201, -2.374] | ✗ |
| reduced - raw | direction precision | +0.024 | [-0.148, +0.216] |  |
| reduced - raw | moving during cue % | -31.831 | [-45.544, -18.147] | ✗ |
| reduced - raw | wrong direction % | -17.771 | [-32.443, -3.232] | ✓ |
| reduced - raw | latency s | +1.668 | [+0.938, +2.262] | ✗ |
| reduced - raw | false starts / trial | -0.133 | [-0.500, +0.200] |  |
| reduced - raw | RMS jerk | -154.687 | [-171.285, -137.494] | ✓ |

One subject (S081), two held-out runs, simulation only.
