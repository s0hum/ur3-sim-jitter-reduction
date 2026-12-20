# Fair comparison and trial-level statistics - S040 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 102.1 | -3.86 | 5.6 | 0.14 | 28.3 | 22.7 | 10.2 | 14.5 | 1.13 |
| Butterworth, Phase 5 params | 0.832 | 1.7 | -2.18 | 4.3 | 0.14 | 23.5 | 19.1 | 8.8 | 8.5 | 1.14 |
| Butterworth, re-tuned on the same sim logs | 0.832 | 1.7 | -2.18 | 4.3 | 0.14 | 23.5 | 19.1 | 8.8 | 8.5 | 1.14 |
| learned, command history only | 1.141 | 7.1 | -2.62 | 18.8 | 0.21 | 88.5 | 69.7 | 13.7 | 21.3 | 1.03 |
| learned, decoder probs only | 0.941 | 6.4 | -2.62 | 11.9 | 0.27 | 52.3 | 40.4 | 11.2 | 12.8 | 1.39 |
| learned, probs + command (deployed) | 1.139 | 8.4 | -2.54 | 24.2 | 0.26 | 92.7 | 68.6 | 11.2 | 24.2 | 0.98 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.171 | [+0.104, +0.239] | ✗ |
| learned - reduced | correct direction % | +10.399 | [+2.453, +18.526] | ✓ |
| learned - reduced | direction precision | +0.085 | [-0.055, +0.239] |  |
| learned - reduced | moving during cue % | +42.568 | [+31.594, +53.419] | ✓ |
| learned - reduced | wrong direction % | +32.169 | [+20.705, +42.934] | ✗ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.667 | [+0.167, +1.167] | ✗ |
| learned - reduced | RMS jerk | +26.409 | [+15.764, +36.926] | ✗ |
| learned - raw | tracking NRMSE | +0.160 | [+0.091, +0.231] | ✗ |
| learned - raw | correct direction % | +9.005 | [+1.136, +17.092] | ✓ |
| learned - raw | direction precision | +0.099 | [-0.038, +0.250] |  |
| learned - raw | moving during cue % | +36.396 | [+25.106, +47.726] | ✓ |
| learned - raw | wrong direction % | +27.390 | [+16.133, +38.167] | ✗ |
| learned - raw | latency s | -0.027 | [-0.380, +0.180] |  |
| learned - raw | false starts / trial | +0.567 | [+0.033, +1.100] | ✗ |
| learned - raw | RMS jerk | -37.714 | [-59.972, -15.354] | ✓ |
| reduced - raw | tracking NRMSE | -0.011 | [-0.030, +0.008] |  |
| reduced - raw | correct direction % | -1.394 | [-3.000, +0.078] |  |
| reduced - raw | direction precision | -0.008 | [-0.056, +0.055] |  |
| reduced - raw | moving during cue % | -6.172 | [-10.966, -1.470] | ✗ |
| reduced - raw | wrong direction % | -4.778 | [-8.957, -0.702] | ✓ |
| reduced - raw | latency s | +0.767 | [+0.520, +1.020] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.367, +0.133] |  |
| reduced - raw | RMS jerk | -64.123 | [-80.543, -47.768] | ✓ |

One subject (S040), two held-out runs, simulation only.
