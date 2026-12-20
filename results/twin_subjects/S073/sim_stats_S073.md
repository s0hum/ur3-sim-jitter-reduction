# Fair comparison and trial-level statistics - S073 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 119.7 | -2.63 | 23.0 | 0.49 | 43.6 | 20.5 | 5.4 | 19.1 | 1.62 |
| Butterworth, Phase 5 params | 0.838 | 2.7 | -2.11 | 19.3 | 0.48 | 36.6 | 17.3 | 9.3 | 15.0 | 1.12 |
| Butterworth, re-tuned on the same sim logs | 0.820 | 0.9 | -1.97 | 17.0 | 0.49 | 31.4 | 14.4 | 7.8 | 9.9 | 1.31 |
| learned, command history only | 0.741 | 0.2 | -2.10 | 7.7 | 0.64 | 11.6 | 4.0 | 2.0 | 2.7 | 2.23 |
| learned, decoder probs only | 0.773 | 0.3 | -1.81 | 31.4 | 0.76 | 42.2 | 10.9 | 6.8 | 3.9 | 1.38 |
| learned, probs + command (deployed) | 0.944 | 0.3 | -1.99 | 29.7 | 0.56 | 54.1 | 24.4 | 4.4 | 3.4 | 1.04 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.027 | [-0.118, +0.061] |  |
| learned - reduced | correct direction % | +4.361 | [-6.873, +16.715] |  |
| learned - reduced | direction precision | +0.127 | [-0.015, +0.294] |  |
| learned - reduced | moving during cue % | +1.987 | [-10.187, +14.297] |  |
| learned - reduced | wrong direction % | -2.374 | [-11.016, +5.981] |  |
| learned - reduced | latency s | +0.231 | [-0.414, +0.828] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.633, -0.067] | ✓ |
| learned - reduced | RMS jerk | -7.087 | [-18.314, +4.167] |  |
| learned - raw | tracking NRMSE | -0.072 | [-0.167, +0.023] |  |
| learned - raw | correct direction % | +0.490 | [-11.734, +13.486] |  |
| learned - raw | direction precision | +0.159 | [-0.021, +0.344] |  |
| learned - raw | moving during cue % | -10.255 | [-23.878, +3.484] |  |
| learned - raw | wrong direction % | -10.746 | [-20.110, -1.691] | ✓ |
| learned - raw | latency s | +0.041 | [-0.771, +0.784] |  |
| learned - raw | false starts / trial | -0.033 | [-0.367, +0.267] |  |
| learned - raw | RMS jerk | -85.440 | [-105.366, -64.201] | ✓ |
| reduced - raw | tracking NRMSE | -0.045 | [-0.075, -0.009] | ✓ |
| reduced - raw | correct direction % | -3.870 | [-6.009, -1.700] | ✗ |
| reduced - raw | direction precision | +0.056 | [-0.095, +0.200] |  |
| reduced - raw | moving during cue % | -12.242 | [-17.478, -7.493] | ✗ |
| reduced - raw | wrong direction % | -8.372 | [-12.403, -4.798] | ✓ |
| reduced - raw | latency s | +0.515 | [+0.124, +0.977] | ✗ |
| reduced - raw | false starts / trial | +0.300 | [+0.033, +0.567] | ✗ |
| reduced - raw | RMS jerk | -78.353 | [-96.945, -59.991] | ✓ |

One subject (S073), two held-out runs, simulation only.
