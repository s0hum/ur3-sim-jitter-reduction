# Fair comparison and trial-level statistics - S045 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.801 | 109.3 | -2.52 | 19.4 | 0.39 | 43.0 | 23.6 | 2.9 | 13.1 | 1.74 |
| Butterworth, Phase 5 params | 0.779 | 2.5 | -2.09 | 16.9 | 0.40 | 35.4 | 18.6 | 5.4 | 10.2 | 1.98 |
| Butterworth, re-tuned on the same sim logs | 0.779 | 2.5 | -2.09 | 16.9 | 0.40 | 35.4 | 18.6 | 5.4 | 10.2 | 1.98 |
| learned, command history only | 0.824 | 0.7 | -1.91 | 13.3 | 0.39 | 30.5 | 17.2 | 6.3 | 7.3 | 2.40 |
| learned, decoder probs only | 0.939 | 0.8 | -2.24 | 33.5 | 0.38 | 86.8 | 53.3 | 11.2 | 9.5 | 0.42 |
| learned, probs + command (deployed) | 0.882 | 0.7 | -2.01 | 28.9 | 0.39 | 55.2 | 26.3 | 8.3 | 8.0 | 1.70 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.029 | [-0.050, +0.104] |  |
| learned - reduced | correct direction % | +9.080 | [+1.250, +17.848] | ✓ |
| learned - reduced | direction precision | -0.008 | [-0.094, +0.058] |  |
| learned - reduced | moving during cue % | +13.483 | [+3.809, +23.652] | ✓ |
| learned - reduced | wrong direction % | +4.403 | [-2.001, +11.111] |  |
| learned - reduced | latency s | -0.477 | [-1.218, +0.240] |  |
| learned - reduced | false starts / trial | +0.233 | [+0.000, +0.467] |  |
| learned - reduced | RMS jerk | +2.299 | [-7.459, +11.838] |  |
| learned - raw | tracking NRMSE | +0.001 | [-0.082, +0.081] |  |
| learned - raw | correct direction % | +6.697 | [-1.091, +15.206] |  |
| learned - raw | direction precision | +0.004 | [-0.088, +0.078] |  |
| learned - raw | moving during cue % | +5.105 | [-5.425, +15.734] |  |
| learned - raw | wrong direction % | -1.593 | [-9.231, +5.912] |  |
| learned - raw | latency s | -0.192 | [-0.942, +0.537] |  |
| learned - raw | false starts / trial | +0.367 | [+0.100, +0.633] | ✗ |
| learned - raw | RMS jerk | -78.506 | [-94.232, -62.897] | ✓ |
| reduced - raw | tracking NRMSE | -0.028 | [-0.042, -0.015] | ✓ |
| reduced - raw | correct direction % | -2.383 | [-3.965, -0.976] | ✗ |
| reduced - raw | direction precision | +0.012 | [-0.007, +0.034] |  |
| reduced - raw | moving during cue % | -8.379 | [-11.165, -5.894] | ✗ |
| reduced - raw | wrong direction % | -5.996 | [-8.840, -3.685] | ✓ |
| reduced - raw | latency s | +0.289 | [+0.247, +0.353] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [+0.000, +0.300] |  |
| reduced - raw | RMS jerk | -80.805 | [-96.680, -64.026] | ✓ |

One subject (S045), two held-out runs, simulation only.
