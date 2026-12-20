# Fair comparison and trial-level statistics - S076 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 160.4 | -3.08 | 23.7 | 0.33 | 66.4 | 42.7 | 11.7 | 30.8 | 1.25 |
| Butterworth, Phase 5 params | 0.960 | 2.1 | -2.45 | 19.6 | 0.34 | 54.1 | 34.5 | 19.0 | 20.8 | 1.36 |
| Butterworth, re-tuned on the same sim logs | 0.989 | 1.7 | -2.31 | 19.3 | 0.33 | 55.1 | 35.9 | 18.5 | 20.6 | 1.60 |
| learned, command history only | 1.016 | 5.4 | -2.76 | 25.3 | 0.36 | 65.8 | 40.5 | 15.6 | 17.2 | 1.41 |
| learned, decoder probs only | 1.102 | 5.4 | -2.55 | 27.9 | 0.32 | 85.0 | 57.1 | 17.1 | 17.2 | 0.95 |
| learned, probs + command (deployed) | 1.101 | 5.7 | -2.56 | 27.8 | 0.32 | 84.2 | 56.4 | 16.6 | 20.1 | 1.37 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.121 | [-0.185, -0.056] | ✓ |
| learned - reduced | correct direction % | -9.268 | [-18.480, -0.886] | ✗ |
| learned - reduced | direction precision | +0.078 | [-0.114, +0.261] |  |
| learned - reduced | moving during cue % | -26.942 | [-35.239, -18.621] | ✗ |
| learned - reduced | wrong direction % | -17.673 | [-25.083, -10.106] | ✓ |
| learned - reduced | latency s | +0.220 | [-0.414, +0.932] |  |
| learned - reduced | false starts / trial | +0.200 | [-0.200, +0.600] |  |
| learned - reduced | RMS jerk | +12.988 | [+0.907, +24.564] | ✗ |
| learned - raw | tracking NRMSE | -0.162 | [-0.228, -0.091] | ✓ |
| learned - raw | correct direction % | -12.928 | [-23.403, -3.468] | ✗ |
| learned - raw | direction precision | +0.065 | [-0.112, +0.240] |  |
| learned - raw | moving during cue % | -36.978 | [-45.393, -28.575] | ✗ |
| learned - raw | wrong direction % | -24.050 | [-32.121, -15.893] | ✓ |
| learned - raw | latency s | +0.646 | [+0.020, +1.338] | ✗ |
| learned - raw | false starts / trial | +0.667 | [+0.200, +1.167] | ✗ |
| learned - raw | RMS jerk | -103.574 | [-119.779, -86.878] | ✓ |
| reduced - raw | tracking NRMSE | -0.041 | [-0.058, -0.024] | ✓ |
| reduced - raw | correct direction % | -3.659 | [-6.571, -0.885] | ✗ |
| reduced - raw | direction precision | +0.007 | [-0.037, +0.056] |  |
| reduced - raw | moving during cue % | -10.036 | [-12.888, -7.233] | ✗ |
| reduced - raw | wrong direction % | -6.377 | [-8.775, -4.061] | ✓ |
| reduced - raw | latency s | +0.325 | [-0.065, +0.608] |  |
| reduced - raw | false starts / trial | +0.467 | [+0.067, +0.933] | ✗ |
| reduced - raw | RMS jerk | -116.562 | [-133.458, -99.757] | ✓ |

One subject (S076), two held-out runs, simulation only.
