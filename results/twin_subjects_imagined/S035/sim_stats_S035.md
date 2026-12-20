# Fair comparison and trial-level statistics - S035 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.818 | 119.8 | -2.67 | 32.8 | 0.58 | 57.3 | 24.5 | 10.7 | 23.1 | 1.25 |
| Butterworth, Phase 5 params | 0.779 | 1.6 | -2.20 | 30.1 | 0.59 | 51.3 | 21.2 | 9.3 | 16.5 | 1.89 |
| Butterworth, re-tuned on the same sim logs | 0.769 | 0.9 | -2.11 | 29.0 | 0.61 | 48.5 | 19.4 | 8.4 | 14.8 | 1.88 |
| learned, command history only | 0.705 | 0.2 | -1.74 | 8.0 | 0.50 | 13.3 | 5.3 | 1.9 | 0.0 | 0.03 |
| learned, decoder probs only | 0.720 | 0.3 | -1.97 | 29.4 | 0.66 | 41.7 | 12.3 | 3.3 | 5.5 | 1.60 |
| learned, probs + command (deployed) | 0.667 | 0.3 | -1.76 | 23.5 | 0.74 | 30.2 | 6.7 | 3.3 | 4.3 | 2.22 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.073 | [-0.171, +0.033] |  |
| learned - reduced | correct direction % | -2.335 | [-16.577, +12.188] |  |
| learned - reduced | direction precision | +0.017 | [-0.259, +0.294] |  |
| learned - reduced | moving during cue % | -7.713 | [-25.046, +9.702] |  |
| learned - reduced | wrong direction % | -5.379 | [-17.058, +6.771] |  |
| learned - reduced | latency s | -0.562 | [-1.464, +0.327] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.533, +0.033] |  |
| learned - reduced | RMS jerk | -8.596 | [-16.061, -1.071] | ✓ |
| learned - raw | tracking NRMSE | -0.092 | [-0.190, +0.014] |  |
| learned - raw | correct direction % | -13.167 | [-26.013, +0.109] |  |
| learned - raw | direction precision | +0.005 | [-0.210, +0.204] |  |
| learned - raw | moving during cue % | -25.248 | [-42.538, -7.749] | ✗ |
| learned - raw | wrong direction % | -12.081 | [-24.567, +0.933] |  |
| learned - raw | latency s | +0.755 | [+0.135, +1.318] | ✗ |
| learned - raw | false starts / trial | -0.500 | [-0.833, -0.167] | ✓ |
| learned - raw | RMS jerk | -95.949 | [-113.346, -79.583] | ✓ |
| reduced - raw | tracking NRMSE | -0.018 | [-0.043, +0.007] |  |
| reduced - raw | correct direction % | -10.832 | [-15.200, -6.703] | ✗ |
| reduced - raw | direction precision | -0.029 | [-0.084, +0.023] |  |
| reduced - raw | moving during cue % | -17.535 | [-22.778, -12.401] | ✗ |
| reduced - raw | wrong direction % | -6.703 | [-10.401, -3.442] | ✓ |
| reduced - raw | latency s | +0.757 | [+0.401, +1.203] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.533, +0.000] |  |
| reduced - raw | RMS jerk | -87.353 | [-106.707, -69.171] | ✓ |

One subject (S035), two held-out runs, simulation only.
