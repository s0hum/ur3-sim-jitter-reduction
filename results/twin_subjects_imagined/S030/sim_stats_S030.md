# Fair comparison and trial-level statistics - S030 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 137.9 | -2.82 | 21.3 | 0.34 | 65.7 | 44.4 | 10.4 | 28.6 | 1.56 |
| Butterworth, Phase 5 params | 0.944 | 1.1 | -2.32 | 19.2 | 0.33 | 58.8 | 39.6 | 14.7 | 20.4 | 1.83 |
| Butterworth, re-tuned on the same sim logs | 0.944 | 1.1 | -2.92 | 18.6 | 0.33 | 57.8 | 39.2 | 12.8 | 20.4 | 1.76 |
| learned, command history only | 1.007 | 11.7 | -2.59 | 19.5 | 0.33 | 64.7 | 45.2 | 37.5 | 45.4 | 1.64 |
| learned, decoder probs only | 1.096 | 5.6 | -2.48 | 36.9 | 0.42 | 87.0 | 50.1 | 14.2 | 8.2 | 0.00 |
| learned, probs + command (deployed) | 1.028 | 8.9 | -2.53 | 33.3 | 0.41 | 82.5 | 49.2 | 22.3 | 23.3 | 1.44 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.021 | [-0.065, +0.101] |  |
| learned - reduced | correct direction % | +10.009 | [+0.204, +19.921] | ✓ |
| learned - reduced | direction precision | -0.024 | [-0.142, +0.090] |  |
| learned - reduced | moving during cue % | +12.283 | [-3.701, +28.398] |  |
| learned - reduced | wrong direction % | +2.274 | [-9.783, +13.374] |  |
| learned - reduced | latency s | -1.313 | [-2.507, -0.060] | ✓ |
| learned - reduced | false starts / trial | +1.633 | [+1.033, +2.267] | ✗ |
| learned - reduced | RMS jerk | +22.683 | [+12.001, +33.432] | ✗ |
| learned - raw | tracking NRMSE | -0.042 | [-0.125, +0.039] |  |
| learned - raw | correct direction % | -1.887 | [-12.144, +8.400] |  |
| learned - raw | direction precision | -0.036 | [-0.170, +0.095] |  |
| learned - raw | moving during cue % | -12.481 | [-26.000, +1.878] |  |
| learned - raw | wrong direction % | -10.594 | [-21.238, +0.068] |  |
| learned - raw | latency s | -0.152 | [-0.792, +0.478] |  |
| learned - raw | false starts / trial | +1.400 | [+0.867, +1.933] | ✗ |
| learned - raw | RMS jerk | -82.380 | [-101.530, -62.125] | ✓ |
| reduced - raw | tracking NRMSE | -0.063 | [-0.128, +0.004] |  |
| reduced - raw | correct direction % | -11.896 | [-18.751, -5.625] | ✗ |
| reduced - raw | direction precision | -0.075 | [-0.197, +0.040] |  |
| reduced - raw | moving during cue % | -24.765 | [-34.528, -14.895] | ✗ |
| reduced - raw | wrong direction % | -12.868 | [-23.458, -2.029] | ✓ |
| reduced - raw | latency s | +1.310 | [+0.578, +1.856] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.567, +0.133] |  |
| reduced - raw | RMS jerk | -105.063 | [-122.429, -87.756] | ✓ |

One subject (S030), two held-out runs, simulation only.
