# Fair comparison and trial-level statistics - S073 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 140.1 | -2.75 | 16.0 | 0.30 | 59.4 | 43.4 | 11.2 | 27.6 | 0.62 |
| Butterworth, Phase 5 params | 0.946 | 1.1 | -2.25 | 13.0 | 0.30 | 51.7 | 38.7 | 13.7 | 15.3 | 1.10 |
| Butterworth, re-tuned on the same sim logs | 0.946 | 1.1 | -2.25 | 13.0 | 0.30 | 51.7 | 38.7 | 13.7 | 15.3 | 1.10 |
| learned, command history only | 1.127 | 9.4 | -2.77 | 27.5 | 0.32 | 86.2 | 58.7 | 22.4 | 38.3 | 0.83 |
| learned, decoder probs only | 1.033 | 4.9 | -2.30 | 19.7 | 0.27 | 71.0 | 51.3 | 7.3 | 4.8 | 0.81 |
| learned, probs + command (deployed) | 1.009 | 6.6 | -2.30 | 22.2 | 0.31 | 71.9 | 49.7 | 10.7 | 13.6 | 1.43 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.131 | [-0.218, -0.026] | ✓ |
| learned - reduced | correct direction % | -7.282 | [-14.379, -0.672] | ✗ |
| learned - reduced | direction precision | +0.001 | [-0.306, +0.288] |  |
| learned - reduced | moving during cue % | -28.923 | [-44.328, -12.797] | ✗ |
| learned - reduced | wrong direction % | -21.642 | [-36.947, -5.499] | ✓ |
| learned - reduced | latency s | +1.667 | [-1.540, +3.760] |  |
| learned - reduced | false starts / trial | -0.533 | [-0.867, -0.167] | ✓ |
| learned - reduced | RMS jerk | -11.763 | [-20.756, -2.908] | ✓ |
| learned - raw | tracking NRMSE | -0.196 | [-0.286, -0.091] | ✓ |
| learned - raw | correct direction % | -10.613 | [-17.613, -3.844] | ✗ |
| learned - raw | direction precision | -0.070 | [-0.336, +0.174] |  |
| learned - raw | moving during cue % | -39.011 | [-53.776, -23.626] | ✗ |
| learned - raw | wrong direction % | -28.398 | [-43.927, -12.206] | ✓ |
| learned - raw | latency s | +0.871 | [-0.294, +2.137] |  |
| learned - raw | false starts / trial | -0.367 | [-0.733, +0.000] |  |
| learned - raw | RMS jerk | -115.013 | [-128.530, -100.623] | ✓ |
| reduced - raw | tracking NRMSE | -0.066 | [-0.096, -0.035] | ✓ |
| reduced - raw | correct direction % | -3.331 | [-6.858, -0.383] | ✗ |
| reduced - raw | direction precision | +0.001 | [-0.063, +0.063] |  |
| reduced - raw | moving during cue % | -10.088 | [-16.849, -3.670] | ✗ |
| reduced - raw | wrong direction % | -6.757 | [-12.020, -2.043] | ✓ |
| reduced - raw | latency s | +0.815 | [+0.435, +1.210] | ✗ |
| reduced - raw | false starts / trial | +0.167 | [-0.100, +0.433] |  |
| reduced - raw | RMS jerk | -103.250 | [-117.899, -88.688] | ✓ |

One subject (S073), two held-out runs, simulation only.
