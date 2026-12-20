# Fair comparison and trial-level statistics - S001 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 100.9 | -3.47 | 8.2 | 0.26 | 36.7 | 28.4 | 12.1 | 14.3 | 1.75 |
| Butterworth, Phase 5 params | 0.825 | 1.3 | -2.25 | 7.1 | 0.27 | 34.7 | 27.5 | 9.8 | 10.5 | 2.32 |
| Butterworth, re-tuned on the same sim logs | 0.799 | 0.3 | -1.98 | 6.0 | 0.32 | 27.7 | 21.7 | 7.5 | 7.4 | 2.51 |
| learned, command history only | 0.746 | 0.7 | -2.30 | 4.1 | 0.28 | 25.5 | 21.4 | 6.5 | 6.7 | 2.60 |
| learned, decoder probs only | 0.806 | 0.6 | -2.15 | 5.7 | 0.36 | 43.5 | 37.8 | 7.0 | 2.6 | 2.80 |
| learned, probs + command (deployed) | 0.784 | 0.7 | -2.19 | 3.7 | 0.28 | 39.6 | 35.9 | 7.9 | 4.1 | 3.06 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.068 | [-0.110, -0.027] | ✓ |
| learned - reduced | correct direction % | -2.076 | [-6.304, +1.007] |  |
| learned - reduced | direction precision | -0.099 | [-0.256, +0.000] |  |
| learned - reduced | moving during cue % | -9.699 | [-17.460, -2.587] | ✗ |
| learned - reduced | wrong direction % | -7.622 | [-15.421, -0.773] | ✓ |
| learned - reduced | latency s | +1.240 | [-0.120, +2.600] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.500, -0.100] | ✓ |
| learned - reduced | RMS jerk | -3.812 | [-11.110, +3.122] |  |
| learned - raw | tracking NRMSE | -0.118 | [-0.164, -0.075] | ✓ |
| learned - raw | correct direction % | -4.730 | [-8.520, -1.467] | ✗ |
| learned - raw | direction precision | -0.107 | [-0.223, -0.010] | ✗ |
| learned - raw | moving during cue % | -19.636 | [-28.114, -11.432] | ✗ |
| learned - raw | wrong direction % | -14.906 | [-23.735, -6.739] | ✓ |
| learned - raw | latency s | +1.685 | [+0.600, +2.770] | ✗ |
| learned - raw | false starts / trial | -0.633 | [-0.967, -0.333] | ✓ |
| learned - raw | RMS jerk | -74.520 | [-89.323, -58.656] | ✓ |
| reduced - raw | tracking NRMSE | -0.050 | [-0.072, -0.030] | ✓ |
| reduced - raw | correct direction % | -2.654 | [-4.942, -0.711] | ✗ |
| reduced - raw | direction precision | +0.013 | [-0.031, +0.056] |  |
| reduced - raw | moving during cue % | -9.937 | [-15.276, -4.487] | ✗ |
| reduced - raw | wrong direction % | -7.284 | [-12.149, -2.361] | ✓ |
| reduced - raw | latency s | +0.445 | [+0.150, +0.720] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.667, -0.033] | ✓ |
| reduced - raw | RMS jerk | -70.708 | [-85.518, -55.096] | ✓ |

One subject (S001), two held-out runs, simulation only.
