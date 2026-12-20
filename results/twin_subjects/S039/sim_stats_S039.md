# Fair comparison and trial-level statistics - S039 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 146.1 | -3.14 | 30.1 | 0.46 | 65.6 | 35.4 | 11.7 | 30.1 | 1.50 |
| Butterworth, Phase 5 params | 0.941 | 3.3 | -2.59 | 28.2 | 0.48 | 59.6 | 31.4 | 21.5 | 24.5 | 1.60 |
| Butterworth, re-tuned on the same sim logs | 0.939 | 0.9 | -2.57 | 25.3 | 0.46 | 55.6 | 30.4 | 11.7 | 17.9 | 1.99 |
| learned, command history only | 0.927 | 0.9 | -2.24 | 23.8 | 0.44 | 54.1 | 30.2 | 15.1 | 14.8 | 1.61 |
| learned, decoder probs only | 0.913 | 0.9 | -2.37 | 31.1 | 0.53 | 59.9 | 28.8 | 11.7 | 12.4 | 1.18 |
| learned, probs + command (deployed) | 0.939 | 1.1 | -2.30 | 31.5 | 0.48 | 66.1 | 34.6 | 14.1 | 13.3 | 0.67 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.060 | [-0.167, +0.054] |  |
| learned - reduced | correct direction % | +0.520 | [-11.743, +13.304] |  |
| learned - reduced | direction precision | -0.007 | [-0.183, +0.172] |  |
| learned - reduced | moving during cue % | +4.953 | [-9.713, +19.759] |  |
| learned - reduced | wrong direction % | +4.434 | [-8.478, +18.365] |  |
| learned - reduced | latency s | -0.156 | [-0.943, +0.623] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.400, +0.333] |  |
| learned - reduced | RMS jerk | -2.390 | [-9.921, +5.303] |  |
| learned - raw | tracking NRMSE | -0.105 | [-0.212, +0.010] |  |
| learned - raw | correct direction % | -2.305 | [-14.729, +10.520] |  |
| learned - raw | direction precision | +0.018 | [-0.173, +0.209] |  |
| learned - raw | moving during cue % | -6.616 | [-21.568, +9.025] |  |
| learned - raw | wrong direction % | -4.311 | [-18.321, +11.018] |  |
| learned - raw | latency s | -0.060 | [-0.766, +0.633] |  |
| learned - raw | false starts / trial | +0.033 | [-0.333, +0.433] |  |
| learned - raw | RMS jerk | -122.758 | [-137.177, -107.358] | ✓ |
| reduced - raw | tracking NRMSE | -0.045 | [-0.086, -0.003] | ✓ |
| reduced - raw | correct direction % | -2.825 | [-6.433, +0.704] |  |
| reduced - raw | direction precision | +0.014 | [-0.047, +0.073] |  |
| reduced - raw | moving during cue % | -11.570 | [-16.278, -7.152] | ✗ |
| reduced - raw | wrong direction % | -8.745 | [-13.814, -3.565] | ✓ |
| reduced - raw | latency s | +0.332 | [-0.011, +0.591] |  |
| reduced - raw | false starts / trial | +0.067 | [-0.267, +0.400] |  |
| reduced - raw | RMS jerk | -120.368 | [-135.646, -104.537] | ✓ |

One subject (S039), two held-out runs, simulation only.
