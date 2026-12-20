# Fair comparison and trial-level statistics - S064 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 154.5 | -2.93 | 18.4 | 0.27 | 53.6 | 35.3 | 9.8 | 29.3 | 1.75 |
| Butterworth, Phase 5 params | 0.953 | 2.0 | -2.50 | 14.7 | 0.27 | 43.6 | 28.8 | 18.0 | 16.5 | 0.83 |
| Butterworth, re-tuned on the same sim logs | 0.907 | 0.5 | -2.13 | 14.4 | 0.31 | 40.5 | 26.1 | 12.2 | 11.4 | 0.70 |
| learned, command history only | 0.760 | 0.2 | -1.98 | 3.7 | 0.24 | 8.1 | 4.4 | 3.4 | 2.7 | 0.40 |
| learned, decoder probs only | 1.122 | 0.4 | -2.30 | 23.3 | 0.27 | 87.2 | 63.9 | 6.8 | 6.5 | 0.00 |
| learned, probs + command (deployed) | 1.069 | 0.5 | -2.36 | 27.0 | 0.30 | 86.5 | 59.5 | 14.1 | 9.5 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.049 | [-0.137, +0.031] |  |
| learned - reduced | correct direction % | -0.649 | [-3.685, +2.373] |  |
| learned - reduced | direction precision | +0.102 | [+0.013, +0.196] | ✓ |
| learned - reduced | moving during cue % | +3.431 | [-9.245, +17.202] |  |
| learned - reduced | wrong direction % | +4.080 | [-8.614, +17.615] |  |
| learned - reduced | latency s | -0.400 | [-0.980, +0.057] |  |
| learned - reduced | false starts / trial | +0.233 | [-0.067, +0.533] |  |
| learned - reduced | RMS jerk | +2.294 | [-5.337, +10.438] |  |
| learned - raw | tracking NRMSE | -0.113 | [-0.193, -0.032] | ✓ |
| learned - raw | correct direction % | -5.418 | [-11.786, +0.845] |  |
| learned - raw | direction precision | +0.011 | [-0.142, +0.169] |  |
| learned - raw | moving during cue % | -14.494 | [-24.686, -3.588] | ✗ |
| learned - raw | wrong direction % | -9.076 | [-19.840, +2.150] |  |
| learned - raw | latency s | +0.120 | [-0.560, +0.740] |  |
| learned - raw | false starts / trial | +0.200 | [-0.133, +0.533] |  |
| learned - raw | RMS jerk | -111.809 | [-131.499, -92.090] | ✓ |
| reduced - raw | tracking NRMSE | -0.064 | [-0.145, +0.026] |  |
| reduced - raw | correct direction % | -4.769 | [-12.678, +2.934] |  |
| reduced - raw | direction precision | -0.004 | [-0.213, +0.205] |  |
| reduced - raw | moving during cue % | -17.925 | [-28.548, -7.377] | ✗ |
| reduced - raw | wrong direction % | -13.156 | [-24.023, -1.383] | ✓ |
| reduced - raw | latency s | +0.506 | [-0.348, +1.374] |  |
| reduced - raw | false starts / trial | -0.033 | [-0.367, +0.267] |  |
| reduced - raw | RMS jerk | -114.103 | [-132.090, -96.737] | ✓ |

One subject (S064), two held-out runs, simulation only.
