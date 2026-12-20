# Fair comparison and trial-level statistics - S099 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 124.0 | -2.68 | 16.5 | 0.41 | 38.2 | 21.7 | 17.6 | 18.2 | 0.88 |
| Butterworth, Phase 5 params | 0.861 | 1.6 | -2.25 | 15.5 | 0.41 | 35.2 | 19.6 | 15.6 | 11.2 | 0.89 |
| Butterworth, re-tuned on the same sim logs | 0.862 | 0.4 | -2.37 | 12.9 | 0.37 | 34.1 | 21.1 | 8.3 | 7.3 | 0.70 |
| learned, command history only | 1.003 | 9.6 | -2.83 | 23.0 | 0.38 | 58.6 | 35.6 | 25.9 | 27.4 | 0.57 |
| learned, decoder probs only | 1.188 | 9.2 | -2.72 | 30.5 | 0.35 | 86.2 | 55.7 | 23.4 | 23.3 | 0.83 |
| learned, probs + command (deployed) | 1.150 | 9.7 | -2.84 | 33.8 | 0.40 | 84.4 | 50.6 | 24.9 | 23.8 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.167 | [+0.074, +0.249] | ✗ |
| learned - reduced | correct direction % | +11.269 | [+3.448, +19.987] | ✓ |
| learned - reduced | direction precision | +0.009 | [-0.094, +0.126] |  |
| learned - reduced | moving during cue % | +33.101 | [+20.859, +45.085] | ✓ |
| learned - reduced | wrong direction % | +21.832 | [+12.341, +31.705] | ✗ |
| learned - reduced | latency s | -0.884 | [-1.902, -0.054] | ✓ |
| learned - reduced | false starts / trial | +1.200 | [+0.633, +1.867] | ✗ |
| learned - reduced | RMS jerk | +9.515 | [-0.271, +19.315] |  |
| learned - raw | tracking NRMSE | +0.117 | [+0.039, +0.190] | ✗ |
| learned - raw | correct direction % | +8.074 | [+2.363, +14.265] | ✓ |
| learned - raw | direction precision | -0.054 | [-0.147, +0.036] |  |
| learned - raw | moving during cue % | +23.800 | [+13.019, +34.354] | ✓ |
| learned - raw | wrong direction % | +15.726 | [+6.121, +25.677] | ✗ |
| learned - raw | latency s | -0.103 | [-0.791, +0.474] |  |
| learned - raw | false starts / trial | +0.667 | [+0.067, +1.367] | ✗ |
| learned - raw | RMS jerk | -76.702 | [-91.579, -61.904] | ✓ |
| reduced - raw | tracking NRMSE | -0.050 | [-0.081, -0.018] | ✓ |
| reduced - raw | correct direction % | -3.195 | [-7.091, +0.672] |  |
| reduced - raw | direction precision | -0.019 | [-0.084, +0.042] |  |
| reduced - raw | moving during cue % | -9.302 | [-14.993, -3.487] | ✗ |
| reduced - raw | wrong direction % | -6.106 | [-10.225, -1.964] | ✓ |
| reduced - raw | latency s | +0.690 | [+0.368, +1.008] | ✗ |
| reduced - raw | false starts / trial | -0.533 | [-0.933, -0.167] | ✓ |
| reduced - raw | RMS jerk | -86.217 | [-102.437, -70.585] | ✓ |

One subject (S099), two held-out runs, simulation only.
