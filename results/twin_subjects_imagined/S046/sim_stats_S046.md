# Fair comparison and trial-level statistics - S046 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.960 | 151.6 | -3.29 | 18.2 | 0.37 | 53.7 | 35.5 | 14.5 | 27.0 | 0.32 |
| Butterworth, Phase 5 params | 0.896 | 2.0 | -2.70 | 16.6 | 0.39 | 47.2 | 30.6 | 22.4 | 16.2 | 0.34 |
| Butterworth, re-tuned on the same sim logs | 0.877 | 1.2 | -2.67 | 16.3 | 0.38 | 46.0 | 29.6 | 20.5 | 14.1 | 0.45 |
| learned, command history only | 1.095 | 10.8 | -2.80 | 25.2 | 0.30 | 85.8 | 60.6 | 31.7 | 42.2 | 0.49 |
| learned, decoder probs only | 0.714 | 1.6 | -1.58 | 0.0 | 0.00 | 1.4 | 1.4 | 2.8 | 0.0 | nan |
| learned, probs + command (deployed) | 0.792 | 5.0 | -1.90 | 1.9 | 0.44 | 16.7 | 14.7 | 12.1 | 6.7 | 2.04 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.082 | [-0.169, +0.014] |  |
| learned - reduced | correct direction % | -12.818 | [-23.923, -2.389] | ✗ |
| learned - reduced | direction precision | -0.028 | [-0.281, +0.213] |  |
| learned - reduced | moving during cue % | -33.667 | [-45.414, -22.182] | ✗ |
| learned - reduced | wrong direction % | -20.848 | [-30.161, -11.965] | ✓ |
| learned - reduced | latency s | +1.595 | [+0.755, +2.760] | ✗ |
| learned - reduced | false starts / trial | +0.400 | [+0.000, +0.833] |  |
| learned - reduced | RMS jerk | -9.925 | [-17.095, -3.055] | ✓ |
| learned - raw | tracking NRMSE | -0.151 | [-0.224, -0.069] | ✓ |
| learned - raw | correct direction % | -14.264 | [-24.365, -4.535] | ✗ |
| learned - raw | direction precision | -0.029 | [-0.234, +0.173] |  |
| learned - raw | moving during cue % | -41.025 | [-52.253, -29.240] | ✗ |
| learned - raw | wrong direction % | -26.762 | [-37.305, -16.551] | ✓ |
| learned - raw | latency s | +2.116 | [+1.592, +2.792] | ✗ |
| learned - raw | false starts / trial | +0.133 | [-0.367, +0.600] |  |
| learned - raw | RMS jerk | -118.827 | [-135.467, -102.204] | ✓ |
| reduced - raw | tracking NRMSE | -0.069 | [-0.117, -0.022] | ✓ |
| reduced - raw | correct direction % | -1.446 | [-5.462, +2.808] |  |
| reduced - raw | direction precision | -0.043 | [-0.148, +0.057] |  |
| reduced - raw | moving during cue % | -7.359 | [-14.153, -0.773] | ✗ |
| reduced - raw | wrong direction % | -5.913 | [-13.307, +1.709] |  |
| reduced - raw | latency s | +0.524 | [+0.258, +0.794] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.733, +0.167] |  |
| reduced - raw | RMS jerk | -108.902 | [-126.561, -91.002] | ✓ |

One subject (S046), two held-out runs, simulation only.
