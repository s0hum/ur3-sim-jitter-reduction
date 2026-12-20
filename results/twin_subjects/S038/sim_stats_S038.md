# Fair comparison and trial-level statistics - S038 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.988 | 143.9 | -3.50 | 23.3 | 0.32 | 60.7 | 37.4 | 11.2 | 25.0 | 1.13 |
| Butterworth, Phase 5 params | 0.953 | 3.2 | -2.58 | 20.2 | 0.31 | 55.2 | 35.0 | 19.5 | 16.7 | 1.30 |
| Butterworth, re-tuned on the same sim logs | 0.952 | 3.2 | -2.69 | 20.4 | 0.32 | 55.0 | 34.6 | 19.5 | 16.7 | 1.25 |
| learned, command history only | 0.805 | 0.2 | -1.78 | 8.6 | 0.28 | 25.4 | 16.8 | 7.3 | 5.3 | 2.33 |
| learned, decoder probs only | 1.077 | 0.4 | -2.17 | 16.5 | 0.21 | 69.1 | 52.6 | 7.3 | 5.6 | 0.36 |
| learned, probs + command (deployed) | 1.078 | 0.4 | -2.37 | 16.6 | 0.22 | 65.6 | 49.0 | 7.8 | 5.8 | 0.62 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.089 | [-0.191, +0.012] |  |
| learned - reduced | correct direction % | -12.954 | [-22.940, -3.318] | ✗ |
| learned - reduced | direction precision | -0.029 | [-0.221, +0.155] |  |
| learned - reduced | moving during cue % | -20.597 | [-36.425, -4.746] | ✗ |
| learned - reduced | wrong direction % | -7.643 | [-20.630, +5.746] |  |
| learned - reduced | latency s | +1.297 | [-0.500, +2.800] |  |
| learned - reduced | false starts / trial | -0.800 | [-1.267, -0.367] | ✓ |
| learned - reduced | RMS jerk | -11.638 | [-21.711, -1.777] | ✓ |
| learned - raw | tracking NRMSE | -0.108 | [-0.214, -0.005] | ✓ |
| learned - raw | correct direction % | -16.579 | [-27.488, -6.511] | ✗ |
| learned - raw | direction precision | -0.118 | [-0.293, +0.038] |  |
| learned - raw | moving during cue % | -25.916 | [-43.392, -8.408] | ✗ |
| learned - raw | wrong direction % | -9.337 | [-24.148, +5.344] |  |
| learned - raw | latency s | +1.311 | [-0.340, +2.811] |  |
| learned - raw | false starts / trial | -0.233 | [-0.500, +0.033] |  |
| learned - raw | RMS jerk | -103.583 | [-123.424, -85.210] | ✓ |
| reduced - raw | tracking NRMSE | -0.020 | [-0.045, +0.008] |  |
| reduced - raw | correct direction % | -3.625 | [-6.529, -1.009] | ✗ |
| reduced - raw | direction precision | -0.023 | [-0.049, +0.001] |  |
| reduced - raw | moving during cue % | -5.319 | [-8.725, -1.688] | ✗ |
| reduced - raw | wrong direction % | -1.694 | [-4.680, +1.413] |  |
| reduced - raw | latency s | +0.044 | [-0.648, +0.545] |  |
| reduced - raw | false starts / trial | +0.567 | [+0.267, +0.900] | ✗ |
| reduced - raw | RMS jerk | -91.945 | [-113.351, -72.299] | ✓ |

One subject (S038), two held-out runs, simulation only.
