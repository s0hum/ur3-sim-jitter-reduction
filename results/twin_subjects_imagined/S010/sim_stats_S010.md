# Fair comparison and trial-level statistics - S010 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 143.2 | -2.53 | 29.0 | 0.38 | 73.9 | 44.9 | 10.7 | 32.0 | 0.74 |
| Butterworth, Phase 5 params | 0.885 | 0.5 | -2.07 | 24.8 | 0.38 | 64.0 | 39.3 | 11.7 | 14.1 | 0.42 |
| Butterworth, re-tuned on the same sim logs | 0.918 | 1.1 | -2.21 | 26.3 | 0.39 | 67.3 | 41.1 | 15.1 | 17.7 | 0.54 |
| learned, command history only | 0.760 | 3.3 | -1.84 | 9.3 | 0.40 | 18.0 | 8.7 | 5.9 | 0.0 | 1.52 |
| learned, decoder probs only | 0.843 | 4.3 | -2.32 | 10.6 | 0.38 | 31.5 | 20.9 | 6.8 | 2.2 | 1.61 |
| learned, probs + command (deployed) | 0.823 | 4.3 | -2.40 | 14.3 | 0.49 | 30.8 | 16.5 | 10.7 | 2.4 | 0.97 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.201 | [-0.297, -0.104] | ✓ |
| learned - reduced | correct direction % | -16.736 | [-28.362, -6.106] | ✗ |
| learned - reduced | direction precision | +0.182 | [-0.533, +0.896] |  |
| learned - reduced | moving during cue % | -51.146 | [-64.581, -36.708] | ✗ |
| learned - reduced | wrong direction % | -34.409 | [-47.887, -21.206] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.600, -0.200] | ✓ |
| learned - reduced | RMS jerk | -12.649 | [-20.216, -4.997] | ✓ |
| learned - raw | tracking NRMSE | -0.241 | [-0.330, -0.156] | ✓ |
| learned - raw | correct direction % | -26.952 | [-39.194, -15.617] | ✗ |
| learned - raw | direction precision | -0.068 | [-0.812, +0.677] |  |
| learned - raw | moving during cue % | -70.006 | [-82.216, -56.248] | ✗ |
| learned - raw | wrong direction % | -43.053 | [-57.121, -29.409] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.500 | [-0.767, -0.233] | ✓ |
| learned - raw | RMS jerk | -115.201 | [-133.817, -97.257] | ✓ |
| reduced - raw | tracking NRMSE | -0.040 | [-0.117, +0.036] |  |
| reduced - raw | correct direction % | -10.216 | [-17.610, -3.012] | ✗ |
| reduced - raw | direction precision | -0.104 | [-0.187, -0.025] | ✗ |
| reduced - raw | moving during cue % | -18.860 | [-31.219, -7.344] | ✗ |
| reduced - raw | wrong direction % | -8.644 | [-19.420, +1.269] |  |
| reduced - raw | latency s | +1.370 | [+0.786, +1.922] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.433, +0.233] |  |
| reduced - raw | RMS jerk | -102.552 | [-124.561, -80.982] | ✓ |

One subject (S010), two held-out runs, simulation only.
