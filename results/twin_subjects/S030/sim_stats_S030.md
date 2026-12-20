# Fair comparison and trial-level statistics - S030 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.898 | 141.6 | -2.35 | 23.0 | 0.51 | 54.2 | 31.2 | 10.4 | 29.3 | 0.94 |
| Butterworth, Phase 5 params | 0.830 | 1.1 | -2.12 | 16.5 | 0.51 | 39.8 | 23.3 | 9.0 | 14.4 | 1.56 |
| Butterworth, re-tuned on the same sim logs | 0.832 | 1.1 | -2.14 | 16.1 | 0.51 | 39.4 | 23.3 | 9.5 | 14.4 | 1.66 |
| learned, command history only | 0.841 | 0.3 | -1.97 | 5.4 | 0.17 | 25.3 | 19.9 | 8.5 | 5.8 | 0.15 |
| learned, decoder probs only | 0.982 | 0.4 | -2.18 | 31.8 | 0.41 | 76.8 | 44.9 | 10.9 | 10.6 | 1.29 |
| learned, probs + command (deployed) | 0.913 | 0.4 | -2.18 | 22.4 | 0.41 | 55.6 | 33.2 | 11.4 | 11.5 | 1.33 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.035 | [-0.141, +0.082] |  |
| learned - reduced | correct direction % | +3.814 | [-9.119, +16.297] |  |
| learned - reduced | direction precision | +0.063 | [-0.355, +0.457] |  |
| learned - reduced | moving during cue % | +4.046 | [-10.670, +18.493] |  |
| learned - reduced | wrong direction % | +0.232 | [-15.654, +16.106] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.667 | [+0.467, +0.867] | ✗ |
| learned - reduced | RMS jerk | +4.633 | [-5.380, +14.653] |  |
| learned - raw | tracking NRMSE | -0.097 | [-0.195, -0.001] | ✓ |
| learned - raw | correct direction % | -10.771 | [-25.052, +3.925] |  |
| learned - raw | direction precision | -0.041 | [-0.337, +0.257] |  |
| learned - raw | moving during cue % | -20.954 | [-35.033, -7.575] | ✗ |
| learned - raw | wrong direction % | -10.183 | [-24.706, +4.860] |  |
| learned - raw | latency s | +0.680 | [-0.375, +1.645] |  |
| learned - raw | false starts / trial | +0.167 | [-0.200, +0.533] |  |
| learned - raw | RMS jerk | -98.588 | [-126.589, -69.939] | ✓ |
| reduced - raw | tracking NRMSE | -0.062 | [-0.133, +0.007] |  |
| reduced - raw | correct direction % | -14.585 | [-22.566, -7.139] | ✗ |
| reduced - raw | direction precision | -0.101 | [-0.212, +0.004] |  |
| reduced - raw | moving during cue % | -25.000 | [-37.445, -13.289] | ✗ |
| reduced - raw | wrong direction % | -10.415 | [-19.444, -1.265] | ✓ |
| reduced - raw | latency s | +1.573 | [+0.727, +2.377] | ✗ |
| reduced - raw | false starts / trial | -0.500 | [-0.800, -0.200] | ✓ |
| reduced - raw | RMS jerk | -103.221 | [-128.011, -77.383] | ✓ |

One subject (S030), two held-out runs, simulation only.
