# Fair comparison and trial-level statistics - S005 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 163.6 | -2.78 | 21.1 | 0.34 | 61.6 | 40.6 | 14.6 | 35.1 | 1.06 |
| Butterworth, Phase 5 params | 0.956 | 2.1 | -2.40 | 19.4 | 0.37 | 52.1 | 32.7 | 20.0 | 20.1 | 0.93 |
| Butterworth, re-tuned on the same sim logs | 0.973 | 1.0 | -2.39 | 21.1 | 0.39 | 54.4 | 33.3 | 15.6 | 17.9 | 1.21 |
| learned, command history only | 0.716 | 2.6 | -1.87 | 1.3 | 0.57 | 2.2 | 1.0 | 2.9 | 1.0 | 2.58 |
| learned, decoder probs only | 1.041 | 7.0 | -2.54 | 28.5 | 0.38 | 73.5 | 45.0 | 17.1 | 15.8 | 0.54 |
| learned, probs + command (deployed) | 0.785 | 5.2 | -2.44 | 6.6 | 0.35 | 16.9 | 10.2 | 12.2 | 8.2 | 1.75 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.135 | [-0.210, -0.061] | ✓ |
| learned - reduced | correct direction % | -7.105 | [-18.567, +2.504] |  |
| learned - reduced | direction precision | -0.054 | [-0.437, +0.324] |  |
| learned - reduced | moving during cue % | -15.422 | [-27.451, -3.882] | ✗ |
| learned - reduced | wrong direction % | -8.317 | [-18.656, +1.213] |  |
| learned - reduced | latency s | -1.015 | [-3.450, +1.420] |  |
| learned - reduced | false starts / trial | +0.533 | [+0.133, +0.933] | ✗ |
| learned - reduced | RMS jerk | -7.118 | [-13.936, -0.373] | ✓ |
| learned - raw | tracking NRMSE | -0.242 | [-0.316, -0.172] | ✓ |
| learned - raw | correct direction % | -15.158 | [-22.321, -8.358] | ✗ |
| learned - raw | direction precision | -0.048 | [-0.265, +0.164] |  |
| learned - raw | moving during cue % | -46.006 | [-55.873, -36.153] | ✗ |
| learned - raw | wrong direction % | -30.849 | [-40.098, -21.423] | ✓ |
| learned - raw | latency s | -0.223 | [-1.014, +0.537] |  |
| learned - raw | false starts / trial | -0.067 | [-0.567, +0.433] |  |
| learned - raw | RMS jerk | -136.197 | [-151.158, -120.037] | ✓ |
| reduced - raw | tracking NRMSE | -0.107 | [-0.173, -0.042] | ✓ |
| reduced - raw | correct direction % | -8.052 | [-17.191, +2.601] |  |
| reduced - raw | direction precision | -0.006 | [-0.199, +0.191] |  |
| reduced - raw | moving during cue % | -30.584 | [-40.799, -19.953] | ✗ |
| reduced - raw | wrong direction % | -22.532 | [-32.365, -12.420] | ✓ |
| reduced - raw | latency s | +0.198 | [-0.908, +1.262] |  |
| reduced - raw | false starts / trial | -0.600 | [-1.000, -0.233] | ✓ |
| reduced - raw | RMS jerk | -129.078 | [-146.384, -110.790] | ✓ |

One subject (S005), two held-out runs, simulation only.
