# Fair comparison and trial-level statistics - S087 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.079 | 151.2 | -2.69 | 9.5 | 0.12 | 78.9 | 69.4 | 9.3 | 32.2 | 2.38 |
| Butterworth, Phase 5 params | 1.022 | 2.0 | -2.39 | 8.3 | 0.12 | 67.0 | 58.7 | 11.2 | 24.0 | 2.33 |
| Butterworth, re-tuned on the same sim logs | 1.000 | 1.2 | -2.28 | 7.8 | 0.12 | 62.9 | 55.1 | 11.7 | 21.8 | 2.46 |
| learned, command history only | 1.033 | 8.6 | -2.53 | 19.3 | 0.25 | 76.1 | 56.9 | 12.7 | 32.5 | 1.82 |
| learned, decoder probs only | 0.855 | 4.6 | -2.01 | 15.0 | 0.28 | 38.7 | 23.6 | 6.3 | 6.1 | 1.45 |
| learned, probs + command (deployed) | 0.864 | 5.8 | -2.46 | 15.0 | 0.33 | 44.0 | 29.0 | 6.8 | 11.2 | 1.24 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.263 | [-0.337, -0.191] | ✓ |
| learned - reduced | correct direction % | +3.978 | [-1.518, +10.292] |  |
| learned - reduced | direction precision | +0.167 | [+0.047, +0.307] | ✓ |
| learned - reduced | moving during cue % | -34.746 | [-45.204, -23.479] | ✗ |
| learned - reduced | wrong direction % | -38.724 | [-48.636, -28.492] | ✓ |
| learned - reduced | latency s | -0.332 | [-0.724, +0.044] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.667, -0.167] | ✓ |
| learned - reduced | RMS jerk | -5.425 | [-14.237, +3.558] |  |
| learned - raw | tracking NRMSE | -0.307 | [-0.385, -0.234] | ✓ |
| learned - raw | correct direction % | +0.654 | [-6.279, +8.225] |  |
| learned - raw | direction precision | +0.176 | [+0.020, +0.339] | ✓ |
| learned - raw | moving during cue % | -49.528 | [-59.506, -39.436] | ✗ |
| learned - raw | wrong direction % | -50.182 | [-60.091, -39.776] | ✓ |
| learned - raw | latency s | -0.030 | [-1.020, +0.750] |  |
| learned - raw | false starts / trial | -0.300 | [-0.600, +0.000] |  |
| learned - raw | RMS jerk | -129.261 | [-143.698, -113.845] | ✓ |
| reduced - raw | tracking NRMSE | -0.044 | [-0.081, -0.006] | ✓ |
| reduced - raw | correct direction % | -3.324 | [-6.888, +0.362] |  |
| reduced - raw | direction precision | -0.016 | [-0.077, +0.045] |  |
| reduced - raw | moving during cue % | -14.782 | [-21.593, -8.039] | ✗ |
| reduced - raw | wrong direction % | -11.459 | [-18.114, -4.534] | ✓ |
| reduced - raw | latency s | +1.037 | [+0.533, +1.553] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.200, +0.400] |  |
| reduced - raw | RMS jerk | -123.836 | [-138.406, -109.291] | ✓ |

One subject (S087), two held-out runs, simulation only.
