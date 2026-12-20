# Fair comparison and trial-level statistics - S084 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.907 | 130.5 | -3.21 | 16.8 | 0.34 | 46.2 | 29.4 | 12.2 | 21.1 | 0.93 |
| Butterworth, Phase 5 params | 0.853 | 1.7 | -2.32 | 15.2 | 0.36 | 39.4 | 24.3 | 12.7 | 12.6 | 1.36 |
| Butterworth, re-tuned on the same sim logs | 0.810 | 0.4 | -2.40 | 14.0 | 0.39 | 34.1 | 20.1 | 10.2 | 8.2 | 0.32 |
| learned, command history only | 0.743 | 0.2 | -2.28 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.843 | 0.2 | -2.26 | 0.1 | 0.01 | 13.9 | 13.8 | 4.4 | 2.9 | 0.04 |
| learned, probs + command (deployed) | 0.866 | 0.3 | -2.28 | 1.0 | 0.06 | 15.4 | 14.4 | 9.3 | 5.3 | 0.89 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.011 | [-0.077, +0.053] |  |
| learned - reduced | correct direction % | -15.049 | [-23.512, -7.433] | ✗ |
| learned - reduced | direction precision | -0.309 | [-0.596, -0.040] | ✗ |
| learned - reduced | moving during cue % | -25.798 | [-37.662, -13.585] | ✗ |
| learned - reduced | wrong direction % | -10.749 | [-21.589, -0.262] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.100 | [-0.233, +0.433] |  |
| learned - reduced | RMS jerk | -9.132 | [-16.261, -2.302] | ✓ |
| learned - raw | tracking NRMSE | -0.060 | [-0.134, +0.015] |  |
| learned - raw | correct direction % | -15.469 | [-24.200, -7.667] | ✗ |
| learned - raw | direction precision | -0.255 | [-0.464, -0.055] | ✗ |
| learned - raw | moving during cue % | -34.650 | [-45.544, -23.523] | ✗ |
| learned - raw | wrong direction % | -19.181 | [-28.543, -9.912] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.167 | [-0.467, +0.133] |  |
| learned - raw | RMS jerk | -112.613 | [-126.365, -98.052] | ✓ |
| reduced - raw | tracking NRMSE | -0.049 | [-0.078, -0.019] | ✓ |
| reduced - raw | correct direction % | -0.419 | [-5.207, +5.054] |  |
| reduced - raw | direction precision | +0.013 | [-0.101, +0.131] |  |
| reduced - raw | moving during cue % | -8.852 | [-15.075, -2.380] | ✗ |
| reduced - raw | wrong direction % | -8.433 | [-13.249, -3.678] | ✓ |
| reduced - raw | latency s | +0.118 | [-0.592, +0.675] |  |
| reduced - raw | false starts / trial | -0.267 | [-0.567, +0.033] |  |
| reduced - raw | RMS jerk | -103.482 | [-119.192, -86.272] | ✓ |

One subject (S084), two held-out runs, simulation only.
