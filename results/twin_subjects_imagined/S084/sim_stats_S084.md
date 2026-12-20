# Fair comparison and trial-level statistics - S084 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.018 | 149.5 | -2.63 | 27.0 | 0.36 | 72.0 | 45.0 | 13.2 | 32.7 | 0.88 |
| Butterworth, Phase 5 params | 0.943 | 1.1 | -2.29 | 22.5 | 0.36 | 61.5 | 39.0 | 15.6 | 18.4 | 1.34 |
| Butterworth, re-tuned on the same sim logs | 0.943 | 1.1 | -2.29 | 22.5 | 0.36 | 61.5 | 39.0 | 15.6 | 18.4 | 1.34 |
| learned, command history only | 1.192 | 10.3 | -2.56 | 20.5 | 0.23 | 89.2 | 68.7 | 19.5 | 44.4 | 0.97 |
| learned, decoder probs only | 0.876 | 5.6 | -2.33 | 6.2 | 0.25 | 35.6 | 29.5 | 11.2 | 8.0 | 1.67 |
| learned, probs + command (deployed) | 0.850 | 5.7 | -2.68 | 6.4 | 0.23 | 32.3 | 25.9 | 14.1 | 8.7 | 1.58 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.167 | [-0.251, -0.086] | ✓ |
| learned - reduced | correct direction % | -15.470 | [-26.752, -4.133] | ✗ |
| learned - reduced | direction precision | -0.028 | [-0.205, +0.160] |  |
| learned - reduced | moving during cue % | -36.940 | [-48.477, -24.950] | ✗ |
| learned - reduced | wrong direction % | -21.471 | [-33.256, -10.252] | ✓ |
| learned - reduced | latency s | -0.913 | [-2.130, +0.193] |  |
| learned - reduced | false starts / trial | +0.267 | [-0.133, +0.667] |  |
| learned - reduced | RMS jerk | -2.251 | [-10.428, +5.979] |  |
| learned - raw | tracking NRMSE | -0.199 | [-0.267, -0.128] | ✓ |
| learned - raw | correct direction % | -19.033 | [-29.681, -8.211] | ✗ |
| learned - raw | direction precision | -0.055 | [-0.213, +0.120] |  |
| learned - raw | moving during cue % | -47.013 | [-58.617, -34.459] | ✗ |
| learned - raw | wrong direction % | -27.981 | [-39.603, -17.064] | ✓ |
| learned - raw | latency s | +0.125 | [-0.750, +0.968] |  |
| learned - raw | false starts / trial | -0.067 | [-0.500, +0.367] |  |
| learned - raw | RMS jerk | -120.253 | [-137.828, -102.129] | ✓ |
| reduced - raw | tracking NRMSE | -0.032 | [-0.087, +0.023] |  |
| reduced - raw | correct direction % | -3.563 | [-9.841, +2.577] |  |
| reduced - raw | direction precision | +0.033 | [-0.049, +0.122] |  |
| reduced - raw | moving during cue % | -10.073 | [-16.376, -4.273] | ✗ |
| reduced - raw | wrong direction % | -6.510 | [-13.752, +0.265] |  |
| reduced - raw | latency s | +0.902 | [+0.569, +1.218] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.633, -0.033] | ✓ |
| reduced - raw | RMS jerk | -118.002 | [-135.815, -100.248] | ✓ |

One subject (S084), two held-out runs, simulation only.
