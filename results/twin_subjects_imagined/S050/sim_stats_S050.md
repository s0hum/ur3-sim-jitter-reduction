# Fair comparison and trial-level statistics - S050 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 136.7 | -2.78 | 11.1 | 0.33 | 36.2 | 25.0 | 9.8 | 23.8 | 2.12 |
| Butterworth, Phase 5 params | 0.819 | 3.1 | -2.65 | 8.9 | 0.33 | 27.9 | 19.0 | 15.1 | 18.2 | 2.42 |
| Butterworth, re-tuned on the same sim logs | 0.841 | 2.1 | -2.07 | 8.2 | 0.30 | 28.8 | 20.6 | 9.8 | 12.8 | 2.14 |
| learned, command history only | 0.713 | 1.7 | -1.51 | 0.2 | 0.18 | 0.9 | 0.6 | 0.0 | 0.0 | 2.18 |
| learned, decoder probs only | 0.879 | 4.6 | -2.05 | 24.8 | 0.34 | 47.2 | 22.4 | 6.3 | 2.9 | 0.56 |
| learned, probs + command (deployed) | 0.877 | 4.6 | -2.18 | 23.9 | 0.39 | 44.0 | 20.1 | 7.8 | 4.1 | 0.86 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.086 | [-0.138, -0.036] | ✓ |
| learned - reduced | correct direction % | -6.555 | [-14.556, +0.824] |  |
| learned - reduced | direction precision | +0.063 | [-0.148, +0.250] |  |
| learned - reduced | moving during cue % | -19.539 | [-31.378, -8.339] | ✗ |
| learned - reduced | wrong direction % | -12.984 | [-21.064, -5.598] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.533 | [-0.867, -0.233] | ✓ |
| learned - reduced | RMS jerk | -13.481 | [-22.238, -4.830] | ✓ |
| learned - raw | tracking NRMSE | -0.126 | [-0.171, -0.084] | ✓ |
| learned - raw | correct direction % | -7.683 | [-15.840, -0.817] | ✗ |
| learned - raw | direction precision | +0.146 | [-0.037, +0.315] |  |
| learned - raw | moving during cue % | -28.362 | [-40.214, -17.172] | ✗ |
| learned - raw | wrong direction % | -20.679 | [-28.701, -13.065] | ✓ |
| learned - raw | latency s | -1.867 | [-2.220, -1.500] | ✓ |
| learned - raw | false starts / trial | -0.567 | [-0.867, -0.300] | ✓ |
| learned - raw | RMS jerk | -104.125 | [-127.861, -80.911] | ✓ |
| reduced - raw | tracking NRMSE | -0.040 | [-0.063, -0.014] | ✓ |
| reduced - raw | correct direction % | -1.128 | [-3.916, +1.545] |  |
| reduced - raw | direction precision | +0.015 | [-0.008, +0.047] |  |
| reduced - raw | moving during cue % | -8.823 | [-14.015, -3.468] | ✗ |
| reduced - raw | wrong direction % | -7.695 | [-11.579, -3.465] | ✓ |
| reduced - raw | latency s | +0.196 | [-0.340, +0.649] |  |
| reduced - raw | false starts / trial | -0.033 | [-0.300, +0.233] |  |
| reduced - raw | RMS jerk | -90.645 | [-115.284, -66.451] | ✓ |

One subject (S050), two held-out runs, simulation only.
