# Fair comparison and trial-level statistics - S104 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.768 | 105.9 | -4.01 | 25.9 | 0.65 | 43.2 | 17.3 | 12.2 | 15.8 | 1.01 |
| Butterworth, Phase 5 params | 0.739 | 1.4 | -2.35 | 24.7 | 0.65 | 40.3 | 15.6 | 7.8 | 9.9 | 1.15 |
| Butterworth, re-tuned on the same sim logs | 0.731 | 0.8 | -2.20 | 24.3 | 0.66 | 38.7 | 14.5 | 7.3 | 9.0 | 1.28 |
| learned, command history only | 1.003 | 0.4 | -2.26 | 43.1 | 0.50 | 87.3 | 44.2 | 12.7 | 9.9 | 1.08 |
| learned, decoder probs only | 0.903 | 0.4 | -2.13 | 48.7 | 0.62 | 78.4 | 29.7 | 11.2 | 9.0 | 1.18 |
| learned, probs + command (deployed) | 0.907 | 0.4 | -2.01 | 48.0 | 0.62 | 78.3 | 30.2 | 7.8 | 7.5 | 1.44 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.117 | [+0.005, +0.232] | ✗ |
| learned - reduced | correct direction % | +9.830 | [-1.695, +21.643] |  |
| learned - reduced | direction precision | -0.103 | [-0.342, +0.135] |  |
| learned - reduced | moving during cue % | +27.499 | [+16.055, +38.833] | ✓ |
| learned - reduced | wrong direction % | +17.668 | [+4.418, +31.125] | ✗ |
| learned - reduced | latency s | -0.131 | [-0.595, +0.300] |  |
| learned - reduced | false starts / trial | +0.200 | [-0.067, +0.467] |  |
| learned - reduced | RMS jerk | +4.108 | [-4.502, +12.724] |  |
| learned - raw | tracking NRMSE | +0.102 | [-0.014, +0.221] |  |
| learned - raw | correct direction % | +8.014 | [-3.279, +19.551] |  |
| learned - raw | direction precision | -0.099 | [-0.321, +0.122] |  |
| learned - raw | moving during cue % | +23.807 | [+10.718, +36.742] | ✓ |
| learned - raw | wrong direction % | +15.793 | [+2.062, +29.989] | ✗ |
| learned - raw | latency s | +0.199 | [-0.290, +0.656] |  |
| learned - raw | false starts / trial | -0.133 | [-0.433, +0.167] |  |
| learned - raw | RMS jerk | -70.383 | [-87.664, -52.050] | ✓ |
| reduced - raw | tracking NRMSE | -0.015 | [-0.039, +0.009] |  |
| reduced - raw | correct direction % | -1.816 | [-4.514, +0.576] |  |
| reduced - raw | direction precision | +0.003 | [-0.046, +0.055] |  |
| reduced - raw | moving during cue % | -3.691 | [-7.985, +0.204] |  |
| reduced - raw | wrong direction % | -1.875 | [-5.861, +1.675] |  |
| reduced - raw | latency s | +0.326 | [+0.069, +0.522] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.533, -0.167] | ✓ |
| reduced - raw | RMS jerk | -74.491 | [-91.371, -57.516] | ✓ |

One subject (S104), two held-out runs, simulation only.
