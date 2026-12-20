# Fair comparison and trial-level statistics - S098 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.017 | 161.6 | -2.54 | 19.6 | 0.27 | 71.2 | 51.6 | 13.2 | 31.8 | 0.18 |
| Butterworth, Phase 5 params | 0.947 | 2.1 | -2.50 | 17.2 | 0.29 | 57.7 | 40.6 | 16.1 | 19.4 | 0.29 |
| Butterworth, re-tuned on the same sim logs | 0.962 | 1.0 | -2.30 | 16.8 | 0.28 | 60.0 | 43.1 | 13.7 | 15.5 | 0.61 |
| learned, command history only | 0.989 | 0.5 | -2.56 | 14.4 | 0.25 | 56.6 | 42.2 | 10.2 | 10.9 | 0.69 |
| learned, decoder probs only | 0.997 | 0.4 | -2.18 | 20.8 | 0.30 | 75.1 | 54.3 | 9.8 | 10.7 | 0.27 |
| learned, probs + command (deployed) | 0.974 | 0.5 | -2.24 | 12.8 | 0.26 | 57.6 | 44.8 | 11.2 | 10.7 | 0.67 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.048 | [-0.177, +0.066] |  |
| learned - reduced | correct direction % | -10.129 | [-20.448, -0.257] | ✗ |
| learned - reduced | direction precision | -0.133 | [-0.317, +0.049] |  |
| learned - reduced | moving during cue % | -13.949 | [-26.638, -1.349] | ✗ |
| learned - reduced | wrong direction % | -3.820 | [-18.065, +9.785] |  |
| learned - reduced | latency s | -0.233 | [-1.980, +1.260] |  |
| learned - reduced | false starts / trial | +0.033 | [-0.233, +0.333] |  |
| learned - reduced | RMS jerk | +0.670 | [-7.619, +8.966] |  |
| learned - raw | tracking NRMSE | -0.088 | [-0.198, +0.019] |  |
| learned - raw | correct direction % | -11.511 | [-21.454, -2.530] | ✗ |
| learned - raw | direction precision | -0.090 | [-0.255, +0.071] |  |
| learned - raw | moving during cue % | -25.430 | [-37.884, -12.882] | ✗ |
| learned - raw | wrong direction % | -13.919 | [-27.443, -0.339] | ✓ |
| learned - raw | latency s | +1.091 | [+0.414, +1.811] | ✗ |
| learned - raw | false starts / trial | -0.200 | [-0.667, +0.267] |  |
| learned - raw | RMS jerk | -125.194 | [-146.890, -102.596] | ✓ |
| reduced - raw | tracking NRMSE | -0.039 | [-0.094, +0.017] |  |
| reduced - raw | correct direction % | -1.382 | [-7.313, +4.830] |  |
| reduced - raw | direction precision | +0.003 | [-0.070, +0.078] |  |
| reduced - raw | moving during cue % | -11.481 | [-19.771, -3.797] | ✗ |
| reduced - raw | wrong direction % | -10.099 | [-17.839, -2.338] | ✓ |
| reduced - raw | latency s | +1.056 | [+0.495, +1.767] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.633, +0.133] |  |
| reduced - raw | RMS jerk | -125.865 | [-147.328, -103.948] | ✓ |

One subject (S098), two held-out runs, simulation only.
