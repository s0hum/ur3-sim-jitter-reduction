# Fair comparison and trial-level statistics - S016 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.944 | 160.1 | -2.82 | 19.9 | 0.32 | 62.0 | 42.1 | 7.8 | 36.4 | 1.69 |
| Butterworth, Phase 5 params | 0.870 | 2.1 | -2.28 | 17.4 | 0.35 | 49.9 | 32.4 | 13.7 | 21.6 | 2.17 |
| Butterworth, re-tuned on the same sim logs | 0.908 | 1.6 | -2.28 | 16.3 | 0.33 | 49.4 | 33.1 | 8.8 | 21.1 | 2.47 |
| learned, command history only | 0.792 | 0.3 | -2.10 | 9.1 | 0.41 | 26.5 | 17.4 | 8.3 | 6.8 | 2.79 |
| learned, decoder probs only | 0.777 | 0.3 | -1.82 | 14.9 | 0.41 | 38.4 | 23.5 | 6.8 | 6.8 | 1.29 |
| learned, probs + command (deployed) | 0.792 | 0.4 | -1.92 | 16.0 | 0.37 | 43.8 | 27.8 | 8.8 | 8.2 | 2.03 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.105 | [-0.164, -0.050] | ✓ |
| learned - reduced | correct direction % | -1.394 | [-7.713, +5.771] |  |
| learned - reduced | direction precision | +0.014 | [-0.166, +0.192] |  |
| learned - reduced | moving during cue % | -7.647 | [-15.969, +0.613] |  |
| learned - reduced | wrong direction % | -6.253 | [-15.857, +3.341] |  |
| learned - reduced | latency s | -0.082 | [-1.146, +0.916] |  |
| learned - reduced | false starts / trial | -0.067 | [-0.267, +0.167] |  |
| learned - reduced | RMS jerk | -13.132 | [-20.776, -5.747] | ✓ |
| learned - raw | tracking NRMSE | -0.159 | [-0.231, -0.090] | ✓ |
| learned - raw | correct direction % | -5.191 | [-11.428, +1.446] |  |
| learned - raw | direction precision | +0.020 | [-0.142, +0.185] |  |
| learned - raw | moving during cue % | -21.790 | [-31.969, -11.522] | ✗ |
| learned - raw | wrong direction % | -16.599 | [-27.812, -5.770] | ✓ |
| learned - raw | latency s | +0.275 | [-0.596, +0.991] |  |
| learned - raw | false starts / trial | +0.100 | [-0.200, +0.367] |  |
| learned - raw | RMS jerk | -139.051 | [-154.373, -123.647] | ✓ |
| reduced - raw | tracking NRMSE | -0.054 | [-0.080, -0.027] | ✓ |
| reduced - raw | correct direction % | -3.797 | [-7.206, -0.492] | ✗ |
| reduced - raw | direction precision | +0.030 | [-0.031, +0.087] |  |
| reduced - raw | moving during cue % | -14.143 | [-19.883, -8.189] | ✗ |
| reduced - raw | wrong direction % | -10.346 | [-15.670, -5.140] | ✓ |
| reduced - raw | latency s | +0.532 | [+0.048, +0.893] | ✗ |
| reduced - raw | false starts / trial | +0.167 | [-0.167, +0.467] |  |
| reduced - raw | RMS jerk | -125.920 | [-143.865, -107.585] | ✓ |

One subject (S016), two held-out runs, simulation only.
