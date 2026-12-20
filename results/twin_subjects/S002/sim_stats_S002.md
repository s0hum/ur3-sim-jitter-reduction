# Fair comparison and trial-level statistics - S002 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 116.0 | -2.74 | 20.2 | 0.44 | 46.7 | 26.5 | 8.3 | 18.7 | 1.94 |
| Butterworth, Phase 5 params | 0.828 | 1.5 | -2.12 | 17.6 | 0.45 | 40.3 | 22.6 | 8.3 | 13.3 | 2.20 |
| Butterworth, re-tuned on the same sim logs | 0.852 | 1.3 | -2.04 | 15.8 | 0.42 | 38.5 | 22.7 | 7.3 | 13.3 | 2.48 |
| learned, command history only | 0.713 | 0.1 | -1.93 | 5.0 | 0.46 | 9.3 | 4.3 | 2.0 | 1.5 | 2.70 |
| learned, decoder probs only | 0.671 | 0.2 | -1.87 | 31.0 | 0.56 | 42.1 | 11.0 | 3.9 | 4.8 | 2.49 |
| learned, probs + command (deployed) | 0.666 | 0.2 | -1.97 | 32.3 | 0.68 | 40.7 | 8.4 | 4.9 | 6.8 | 2.41 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.173 | [-0.255, -0.093] | ✓ |
| learned - reduced | correct direction % | +10.408 | [-2.167, +23.909] |  |
| learned - reduced | direction precision | +0.234 | [-0.014, +0.483] |  |
| learned - reduced | moving during cue % | -3.859 | [-16.504, +9.218] |  |
| learned - reduced | wrong direction % | -14.267 | [-24.213, -4.759] | ✓ |
| learned - reduced | latency s | +0.191 | [-0.600, +0.840] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.467, +0.000] |  |
| learned - reduced | RMS jerk | -7.442 | [-15.193, +0.005] |  |
| learned - raw | tracking NRMSE | -0.193 | [-0.281, -0.105] | ✓ |
| learned - raw | correct direction % | +6.169 | [-7.470, +20.484] |  |
| learned - raw | direction precision | +0.219 | [-0.012, +0.445] |  |
| learned - raw | moving during cue % | -12.297 | [-25.447, +1.362] |  |
| learned - raw | wrong direction % | -18.466 | [-29.099, -8.272] | ✓ |
| learned - raw | latency s | +0.018 | [-0.978, +0.867] |  |
| learned - raw | false starts / trial | -0.233 | [-0.633, +0.133] |  |
| learned - raw | RMS jerk | -95.616 | [-110.536, -80.386] | ✓ |
| reduced - raw | tracking NRMSE | -0.019 | [-0.037, -0.002] | ✓ |
| reduced - raw | correct direction % | -4.239 | [-6.355, -2.208] | ✗ |
| reduced - raw | direction precision | -0.009 | [-0.055, +0.037] |  |
| reduced - raw | moving during cue % | -8.437 | [-11.777, -5.414] | ✗ |
| reduced - raw | wrong direction % | -4.199 | [-6.728, -1.848] | ✓ |
| reduced - raw | latency s | +0.495 | [+0.313, +0.761] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.333, +0.300] |  |
| reduced - raw | RMS jerk | -88.174 | [-103.462, -73.200] | ✓ |

One subject (S002), two held-out runs, simulation only.
