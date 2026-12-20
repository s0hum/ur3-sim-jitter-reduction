# Fair comparison and trial-level statistics - S091 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.903 | 131.4 | -3.37 | 24.5 | 0.43 | 61.9 | 37.3 | 12.7 | 22.3 | 0.62 |
| Butterworth, Phase 5 params | 0.860 | 1.7 | -2.32 | 21.7 | 0.42 | 55.3 | 33.5 | 13.2 | 15.8 | 0.98 |
| Butterworth, re-tuned on the same sim logs | 0.849 | 1.0 | -2.21 | 21.1 | 0.42 | 53.7 | 32.5 | 13.2 | 14.3 | 1.12 |
| learned, command history only | 0.921 | 6.8 | -2.58 | 28.3 | 0.45 | 69.6 | 41.3 | 15.6 | 15.8 | 0.82 |
| learned, decoder probs only | 0.854 | 7.2 | -2.46 | 28.0 | 0.45 | 65.2 | 37.1 | 12.7 | 11.6 | 0.62 |
| learned, probs + command (deployed) | 0.839 | 7.0 | -2.40 | 27.0 | 0.44 | 62.9 | 35.8 | 15.6 | 11.9 | 0.26 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.090 | [-0.165, -0.010] | ✓ |
| learned - reduced | correct direction % | -0.155 | [-7.885, +7.256] |  |
| learned - reduced | direction precision | +0.017 | [-0.118, +0.150] |  |
| learned - reduced | moving during cue % | -9.625 | [-24.342, +4.812] |  |
| learned - reduced | wrong direction % | -9.470 | [-22.652, +3.604] |  |
| learned - reduced | latency s | -0.318 | [-0.680, +0.032] |  |
| learned - reduced | false starts / trial | +0.233 | [-0.100, +0.600] |  |
| learned - reduced | RMS jerk | +2.607 | [-7.618, +12.678] |  |
| learned - raw | tracking NRMSE | -0.093 | [-0.167, -0.011] | ✓ |
| learned - raw | correct direction % | -2.636 | [-12.593, +7.049] |  |
| learned - raw | direction precision | +0.068 | [-0.059, +0.206] |  |
| learned - raw | moving during cue % | -14.277 | [-29.414, +0.899] |  |
| learned - raw | wrong direction % | -11.641 | [-24.250, +1.342] |  |
| learned - raw | latency s | -0.302 | [-0.822, +0.125] |  |
| learned - raw | false starts / trial | +0.133 | [-0.233, +0.533] |  |
| learned - raw | RMS jerk | -89.599 | [-105.618, -73.482] | ✓ |
| reduced - raw | tracking NRMSE | -0.003 | [-0.028, +0.022] |  |
| reduced - raw | correct direction % | -2.481 | [-6.312, +1.469] |  |
| reduced - raw | direction precision | +0.037 | [-0.015, +0.106] |  |
| reduced - raw | moving during cue % | -4.652 | [-8.630, -0.500] | ✗ |
| reduced - raw | wrong direction % | -2.171 | [-5.438, +1.145] |  |
| reduced - raw | latency s | +0.293 | [-0.313, +0.816] |  |
| reduced - raw | false starts / trial | -0.100 | [-0.433, +0.233] |  |
| reduced - raw | RMS jerk | -92.206 | [-109.062, -74.991] | ✓ |

One subject (S091), two held-out runs, simulation only.
