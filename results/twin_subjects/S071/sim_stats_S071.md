# Fair comparison and trial-level statistics - S071 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.850 | 94.9 | -2.47 | 12.3 | 0.31 | 41.3 | 29.0 | 11.7 | 11.7 | 1.50 |
| Butterworth, Phase 5 params | 0.817 | 1.3 | -2.02 | 12.5 | 0.34 | 38.7 | 26.2 | 11.2 | 8.8 | 1.69 |
| Butterworth, re-tuned on the same sim logs | 0.807 | 0.7 | -1.99 | 12.2 | 0.35 | 37.6 | 25.4 | 9.8 | 8.3 | 1.83 |
| learned, command history only | 1.045 | 0.3 | -2.29 | 27.9 | 0.30 | 89.0 | 61.1 | 8.9 | 10.0 | 1.41 |
| learned, decoder probs only | 0.909 | 0.4 | -2.06 | 26.1 | 0.38 | 68.2 | 42.1 | 7.9 | 9.3 | 1.59 |
| learned, probs + command (deployed) | 0.869 | 0.4 | -2.01 | 25.3 | 0.41 | 62.3 | 36.9 | 8.4 | 9.5 | 1.20 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.014 | [-0.035, +0.067] |  |
| learned - reduced | correct direction % | +1.336 | [-4.750, +7.572] |  |
| learned - reduced | direction precision | +0.093 | [-0.101, +0.295] |  |
| learned - reduced | moving during cue % | +5.218 | [-1.853, +12.688] |  |
| learned - reduced | wrong direction % | +3.881 | [-2.587, +11.257] |  |
| learned - reduced | latency s | -0.224 | [-0.548, +0.100] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.267, +0.200] |  |
| learned - reduced | RMS jerk | -1.230 | [-8.865, +6.319] |  |
| learned - raw | tracking NRMSE | -0.020 | [-0.074, +0.035] |  |
| learned - raw | correct direction % | -0.037 | [-6.404, +6.098] |  |
| learned - raw | direction precision | +0.096 | [-0.084, +0.283] |  |
| learned - raw | moving during cue % | -1.798 | [-8.636, +4.987] |  |
| learned - raw | wrong direction % | -1.761 | [-9.033, +5.799] |  |
| learned - raw | latency s | +0.227 | [-0.110, +0.537] |  |
| learned - raw | false starts / trial | -0.367 | [-0.633, -0.100] | ✓ |
| learned - raw | RMS jerk | -61.035 | [-79.134, -43.344] | ✓ |
| reduced - raw | tracking NRMSE | -0.035 | [-0.059, -0.011] | ✓ |
| reduced - raw | correct direction % | -1.374 | [-3.723, +1.118] |  |
| reduced - raw | direction precision | -0.013 | [-0.043, +0.011] |  |
| reduced - raw | moving during cue % | -7.016 | [-11.538, -2.360] | ✗ |
| reduced - raw | wrong direction % | -5.642 | [-9.723, -1.890] | ✓ |
| reduced - raw | latency s | +0.486 | [+0.311, +0.660] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.600, -0.067] | ✓ |
| reduced - raw | RMS jerk | -59.805 | [-76.670, -43.601] | ✓ |

One subject (S071), two held-out runs, simulation only.
