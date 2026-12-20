# Fair comparison and trial-level statistics - S060 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 132.5 | -2.47 | 33.1 | 0.60 | 56.6 | 23.5 | 8.8 | 25.2 | 1.75 |
| Butterworth, Phase 5 params | 0.829 | 1.7 | -2.11 | 28.9 | 0.60 | 48.3 | 19.3 | 14.1 | 18.4 | 2.23 |
| Butterworth, re-tuned on the same sim logs | 0.828 | 0.9 | -2.20 | 27.3 | 0.60 | 45.1 | 17.8 | 11.7 | 16.7 | 2.12 |
| learned, command history only | 0.706 | 0.1 | -2.02 | 1.7 | 1.00 | 1.7 | 0.0 | 1.0 | 0.0 | 3.06 |
| learned, decoder probs only | 0.702 | 0.2 | -1.86 | 16.7 | 0.96 | 17.9 | 1.2 | 1.5 | 1.9 | 2.20 |
| learned, probs + command (deployed) | 0.712 | 0.3 | -1.76 | 22.8 | 0.86 | 28.7 | 5.8 | 2.0 | 3.9 | 1.74 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.079 | [-0.181, +0.027] |  |
| learned - reduced | correct direction % | -5.199 | [-16.909, +6.511] |  |
| learned - reduced | direction precision | -0.120 | [-0.327, +0.093] |  |
| learned - reduced | moving during cue % | -10.002 | [-24.549, +3.718] |  |
| learned - reduced | wrong direction % | -4.804 | [-12.971, +3.511] |  |
| learned - reduced | latency s | +0.199 | [-0.466, +0.877] |  |
| learned - reduced | false starts / trial | -0.867 | [-1.267, -0.500] | ✓ |
| learned - reduced | RMS jerk | -17.999 | [-25.648, -10.232] | ✓ |
| learned - raw | tracking NRMSE | -0.149 | [-0.262, -0.033] | ✓ |
| learned - raw | correct direction % | -9.998 | [-20.067, +0.396] |  |
| learned - raw | direction precision | -0.057 | [-0.228, +0.116] |  |
| learned - raw | moving during cue % | -24.528 | [-37.969, -11.599] | ✗ |
| learned - raw | wrong direction % | -14.530 | [-24.369, -4.583] | ✓ |
| learned - raw | latency s | -0.251 | [-0.995, +0.451] |  |
| learned - raw | false starts / trial | -0.400 | [-0.700, -0.133] | ✓ |
| learned - raw | RMS jerk | -111.262 | [-129.702, -93.150] | ✓ |
| reduced - raw | tracking NRMSE | -0.070 | [-0.112, -0.030] | ✓ |
| reduced - raw | correct direction % | -4.799 | [-8.043, -1.478] | ✗ |
| reduced - raw | direction precision | +0.053 | [-0.015, +0.120] |  |
| reduced - raw | moving during cue % | -14.525 | [-19.963, -9.338] | ✗ |
| reduced - raw | wrong direction % | -9.726 | [-13.669, -6.076] | ✓ |
| reduced - raw | latency s | +0.309 | [-0.157, +0.734] |  |
| reduced - raw | false starts / trial | +0.467 | [+0.033, +0.933] | ✗ |
| reduced - raw | RMS jerk | -93.263 | [-113.566, -73.519] | ✓ |

One subject (S060), two held-out runs, simulation only.
