# Fair comparison and trial-level statistics - S036 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.885 | 114.1 | -3.32 | 6.9 | 0.17 | 44.4 | 37.5 | 6.8 | 19.1 | 2.19 |
| Butterworth, Phase 5 params | 0.845 | 1.5 | -2.40 | 4.8 | 0.15 | 37.1 | 32.3 | 7.8 | 10.4 | 2.60 |
| Butterworth, re-tuned on the same sim logs | 0.845 | 1.5 | -2.40 | 4.8 | 0.15 | 37.1 | 32.3 | 7.8 | 10.4 | 2.60 |
| learned, command history only | 0.743 | 0.1 | -2.19 | 1.0 | 0.19 | 4.9 | 3.9 | 1.0 | 0.5 | 2.96 |
| learned, decoder probs only | 0.855 | 0.2 | -1.90 | 3.3 | 0.11 | 43.5 | 40.2 | 5.9 | 4.8 | 2.59 |
| learned, probs + command (deployed) | 0.854 | 0.2 | -1.97 | 3.6 | 0.11 | 40.1 | 36.4 | 2.9 | 5.6 | 3.17 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.043 | [-0.090, +0.002] |  |
| learned - reduced | correct direction % | -2.909 | [-6.672, +0.201] |  |
| learned - reduced | direction precision | -0.046 | [-0.274, +0.168] |  |
| learned - reduced | moving during cue % | -9.555 | [-21.077, +1.816] |  |
| learned - reduced | wrong direction % | -6.646 | [-18.825, +5.222] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.667, -0.167] | ✓ |
| learned - reduced | RMS jerk | -9.419 | [-17.808, -0.926] | ✓ |
| learned - raw | tracking NRMSE | -0.081 | [-0.125, -0.040] | ✓ |
| learned - raw | correct direction % | -5.602 | [-9.035, -2.640] | ✗ |
| learned - raw | direction precision | -0.102 | [-0.275, +0.069] |  |
| learned - raw | moving during cue % | -19.066 | [-31.002, -7.494] | ✗ |
| learned - raw | wrong direction % | -13.465 | [-25.802, -1.420] | ✓ |
| learned - raw | latency s | -0.747 | [-3.240, +0.800] |  |
| learned - raw | false starts / trial | -0.300 | [-0.533, -0.067] | ✓ |
| learned - raw | RMS jerk | -91.556 | [-107.475, -75.054] | ✓ |
| reduced - raw | tracking NRMSE | -0.038 | [-0.056, -0.020] | ✓ |
| reduced - raw | correct direction % | -2.693 | [-4.868, -0.529] | ✗ |
| reduced - raw | direction precision | -0.000 | [-0.076, +0.094] |  |
| reduced - raw | moving during cue % | -9.511 | [-13.185, -5.830] | ✗ |
| reduced - raw | wrong direction % | -6.819 | [-10.131, -3.613] | ✓ |
| reduced - raw | latency s | +0.449 | [+0.374, +0.526] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.167, +0.367] |  |
| reduced - raw | RMS jerk | -82.137 | [-98.205, -65.988] | ✓ |

One subject (S036), two held-out runs, simulation only.
