# Fair comparison and trial-level statistics - S083 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.048 | 135.8 | -2.57 | 15.1 | 0.22 | 70.8 | 55.7 | 14.0 | 26.5 | 1.75 |
| Butterworth, Phase 5 params | 1.004 | 1.7 | -2.35 | 13.5 | 0.21 | 65.4 | 52.0 | 15.4 | 18.8 | 1.37 |
| Butterworth, re-tuned on the same sim logs | 0.957 | 0.5 | -2.07 | 10.7 | 0.18 | 59.0 | 48.3 | 11.7 | 14.3 | 1.59 |
| learned, command history only | 1.087 | 9.2 | -2.57 | 16.6 | 0.21 | 79.8 | 63.2 | 20.1 | 26.0 | 1.57 |
| learned, decoder probs only | 1.123 | 7.3 | -2.63 | 19.1 | 0.22 | 87.0 | 67.9 | 15.4 | 17.9 | 2.16 |
| learned, probs + command (deployed) | 1.129 | 9.0 | -2.63 | 17.3 | 0.20 | 85.3 | 67.9 | 20.1 | 23.6 | 2.01 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.061 | [+0.017, +0.106] | ✗ |
| learned - reduced | correct direction % | +6.228 | [+2.401, +10.829] | ✓ |
| learned - reduced | direction precision | -0.004 | [-0.059, +0.036] |  |
| learned - reduced | moving during cue % | +19.477 | [+9.598, +28.161] | ✓ |
| learned - reduced | wrong direction % | +13.250 | [+4.234, +21.289] | ✗ |
| learned - reduced | latency s | -0.280 | [-0.895, +0.570] |  |
| learned - reduced | false starts / trial | +0.600 | [+0.167, +1.067] | ✗ |
| learned - reduced | RMS jerk | +10.337 | [+1.860, +19.142] | ✗ |
| learned - raw | tracking NRMSE | -0.023 | [-0.070, +0.026] |  |
| learned - raw | correct direction % | +0.487 | [-3.881, +5.629] |  |
| learned - raw | direction precision | +0.005 | [-0.063, +0.073] |  |
| learned - raw | moving during cue % | -0.233 | [-9.213, +8.066] |  |
| learned - raw | wrong direction % | -0.719 | [-8.781, +7.220] |  |
| learned - raw | latency s | +0.184 | [+0.068, +0.320] | ✗ |
| learned - raw | false starts / trial | +0.367 | [-0.100, +0.833] |  |
| learned - raw | RMS jerk | -91.379 | [-105.667, -78.247] | ✓ |
| reduced - raw | tracking NRMSE | -0.083 | [-0.130, -0.039] | ✓ |
| reduced - raw | correct direction % | -5.741 | [-9.812, -2.402] | ✗ |
| reduced - raw | direction precision | -0.025 | [-0.077, +0.021] |  |
| reduced - raw | moving during cue % | -19.710 | [-27.605, -12.453] | ✗ |
| reduced - raw | wrong direction % | -13.969 | [-20.848, -7.232] | ✓ |
| reduced - raw | latency s | +0.407 | [-0.390, +0.970] |  |
| reduced - raw | false starts / trial | -0.233 | [-0.600, +0.133] |  |
| reduced - raw | RMS jerk | -101.716 | [-117.717, -86.141] | ✓ |

One subject (S083), two held-out runs, simulation only.
