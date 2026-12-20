# Fair comparison and trial-level statistics - S036 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 160.5 | -3.49 | 17.5 | 0.27 | 63.6 | 46.1 | 11.2 | 36.4 | 1.88 |
| Butterworth, Phase 5 params | 0.942 | 3.6 | -2.88 | 13.7 | 0.25 | 54.7 | 41.0 | 20.0 | 29.8 | 1.38 |
| Butterworth, re-tuned on the same sim logs | 0.923 | 1.0 | -2.19 | 12.6 | 0.24 | 50.9 | 38.3 | 11.7 | 20.8 | 2.08 |
| learned, command history only | 0.878 | 0.4 | -2.06 | 7.5 | 0.24 | 30.5 | 23.0 | 8.3 | 8.0 | 1.61 |
| learned, decoder probs only | 1.010 | 0.4 | -2.03 | 16.2 | 0.23 | 69.9 | 53.7 | 9.3 | 10.2 | 2.53 |
| learned, probs + command (deployed) | 0.937 | 0.5 | -2.03 | 19.0 | 0.31 | 64.5 | 45.5 | 9.3 | 12.4 | 1.60 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.076 | [-0.157, -0.002] | ✓ |
| learned - reduced | correct direction % | +3.489 | [-5.754, +14.008] |  |
| learned - reduced | direction precision | +0.090 | [-0.075, +0.268] |  |
| learned - reduced | moving during cue % | -3.954 | [-16.932, +8.391] |  |
| learned - reduced | wrong direction % | -7.443 | [-20.571, +4.980] |  |
| learned - reduced | latency s | +1.076 | [+0.776, +1.448] | ✗ |
| learned - reduced | false starts / trial | -0.167 | [-0.433, +0.100] |  |
| learned - reduced | RMS jerk | -8.364 | [-16.892, +0.025] |  |
| learned - raw | tracking NRMSE | -0.129 | [-0.212, -0.054] | ✓ |
| learned - raw | correct direction % | -4.893 | [-15.472, +6.624] |  |
| learned - raw | direction precision | +0.073 | [-0.092, +0.251] |  |
| learned - raw | moving during cue % | -21.849 | [-36.295, -7.686] | ✗ |
| learned - raw | wrong direction % | -16.956 | [-29.408, -4.490] | ✓ |
| learned - raw | latency s | +0.497 | [-0.490, +1.490] |  |
| learned - raw | false starts / trial | -0.233 | [-0.567, +0.100] |  |
| learned - raw | RMS jerk | -127.461 | [-141.946, -111.936] | ✓ |
| reduced - raw | tracking NRMSE | -0.053 | [-0.086, -0.020] | ✓ |
| reduced - raw | correct direction % | -8.382 | [-11.865, -4.885] | ✗ |
| reduced - raw | direction precision | -0.040 | [-0.087, +0.007] |  |
| reduced - raw | moving during cue % | -17.895 | [-23.924, -11.633] | ✗ |
| reduced - raw | wrong direction % | -9.512 | [-15.359, -3.934] | ✓ |
| reduced - raw | latency s | +0.391 | [-0.314, +0.876] |  |
| reduced - raw | false starts / trial | -0.067 | [-0.400, +0.267] |  |
| reduced - raw | RMS jerk | -119.097 | [-136.383, -101.280] | ✓ |

One subject (S036), two held-out runs, simulation only.
