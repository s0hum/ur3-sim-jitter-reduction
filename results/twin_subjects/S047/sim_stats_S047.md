# Fair comparison and trial-level statistics - S047 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.983 | 146.1 | -2.73 | 22.5 | 0.34 | 73.2 | 50.7 | 12.2 | 26.7 | 0.62 |
| Butterworth, Phase 5 params | 0.904 | 1.9 | -2.40 | 21.9 | 0.38 | 61.8 | 39.9 | 14.1 | 15.8 | 0.74 |
| Butterworth, re-tuned on the same sim logs | 0.900 | 1.9 | -2.38 | 22.1 | 0.39 | 61.2 | 39.1 | 14.6 | 15.8 | 0.81 |
| learned, command history only | 0.932 | 9.7 | -2.59 | 29.1 | 0.42 | 70.5 | 41.4 | 21.0 | 33.0 | 0.92 |
| learned, decoder probs only | 0.996 | 7.6 | -2.61 | 34.9 | 0.42 | 83.5 | 48.6 | 20.5 | 15.0 | 0.34 |
| learned, probs + command (deployed) | 0.854 | 7.7 | -2.68 | 28.7 | 0.48 | 59.6 | 30.9 | 10.7 | 14.5 | 0.88 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.089 | [-0.193, +0.019] |  |
| learned - reduced | correct direction % | +0.040 | [-14.413, +14.277] |  |
| learned - reduced | direction precision | +0.096 | [-0.100, +0.290] |  |
| learned - reduced | moving during cue % | -15.143 | [-30.475, +0.847] |  |
| learned - reduced | wrong direction % | -15.184 | [-27.942, -2.931] | ✓ |
| learned - reduced | latency s | +0.594 | [-0.332, +1.606] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.467, +0.267] |  |
| learned - reduced | RMS jerk | -0.158 | [-8.983, +8.378] |  |
| learned - raw | tracking NRMSE | -0.197 | [-0.296, -0.095] | ✓ |
| learned - raw | correct direction % | +2.013 | [-10.434, +14.372] |  |
| learned - raw | direction precision | +0.260 | [+0.073, +0.446] | ✓ |
| learned - raw | moving during cue % | -28.950 | [-41.879, -15.044] | ✗ |
| learned - raw | wrong direction % | -30.963 | [-44.632, -17.065] | ✓ |
| learned - raw | latency s | +0.788 | [+0.073, +1.568] | ✗ |
| learned - raw | false starts / trial | -0.200 | [-0.567, +0.167] |  |
| learned - raw | RMS jerk | -109.333 | [-125.828, -92.857] | ✓ |
| reduced - raw | tracking NRMSE | -0.108 | [-0.144, -0.072] | ✓ |
| reduced - raw | correct direction % | +1.973 | [-3.241, +7.820] |  |
| reduced - raw | direction precision | +0.071 | [+0.011, +0.154] | ✓ |
| reduced - raw | moving during cue % | -13.806 | [-22.549, -4.743] | ✗ |
| reduced - raw | wrong direction % | -15.779 | [-22.651, -9.095] | ✓ |
| reduced - raw | latency s | +0.232 | [-0.203, +0.620] |  |
| reduced - raw | false starts / trial | -0.100 | [-0.400, +0.200] |  |
| reduced - raw | RMS jerk | -109.175 | [-127.958, -90.473] | ✓ |

One subject (S047), two held-out runs, simulation only.
