# Fair comparison and trial-level statistics - S022 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.886 | 133.5 | -2.55 | 16.3 | 0.36 | 45.2 | 28.9 | 8.9 | 22.4 | 1.25 |
| Butterworth, Phase 5 params | 0.838 | 1.7 | -2.31 | 13.0 | 0.37 | 36.7 | 23.8 | 7.5 | 11.5 | 1.81 |
| Butterworth, re-tuned on the same sim logs | 0.852 | 1.2 | -2.00 | 13.3 | 0.37 | 37.7 | 24.4 | 7.5 | 11.5 | 2.19 |
| learned, command history only | 0.784 | 0.2 | -1.60 | 1.8 | 0.12 | 13.2 | 11.4 | 0.9 | 2.4 | 3.08 |
| learned, decoder probs only | 0.868 | 0.2 | -1.70 | 8.5 | 0.26 | 35.7 | 27.2 | 2.8 | 3.6 | 1.25 |
| learned, probs + command (deployed) | 0.898 | 0.3 | -1.89 | 14.9 | 0.31 | 49.2 | 34.3 | 5.6 | 6.0 | 1.54 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.058 | [-0.143, +0.029] |  |
| learned - reduced | correct direction % | -1.412 | [-11.258, +9.364] |  |
| learned - reduced | direction precision | +0.109 | [-0.206, +0.397] |  |
| learned - reduced | moving during cue % | -8.772 | [-21.595, +3.842] |  |
| learned - reduced | wrong direction % | -7.360 | [-18.066, +3.484] |  |
| learned - reduced | latency s | +0.232 | [-1.056, +1.520] |  |
| learned - reduced | false starts / trial | -0.500 | [-0.867, -0.167] | ✓ |
| learned - reduced | RMS jerk | -12.387 | [-20.096, -4.883] | ✓ |
| learned - raw | tracking NRMSE | -0.098 | [-0.186, -0.008] | ✓ |
| learned - raw | correct direction % | -4.883 | [-15.408, +6.265] |  |
| learned - raw | direction precision | +0.081 | [-0.205, +0.357] |  |
| learned - raw | moving during cue % | -16.983 | [-31.069, -3.146] | ✗ |
| learned - raw | wrong direction % | -12.100 | [-23.805, -0.332] | ✓ |
| learned - raw | latency s | +0.548 | [-0.784, +1.880] |  |
| learned - raw | false starts / trial | -0.300 | [-0.700, +0.067] |  |
| learned - raw | RMS jerk | -98.252 | [-119.653, -76.447] | ✓ |
| reduced - raw | tracking NRMSE | -0.040 | [-0.054, -0.027] | ✓ |
| reduced - raw | correct direction % | -3.470 | [-5.944, -1.296] | ✗ |
| reduced - raw | direction precision | +0.001 | [-0.036, +0.037] |  |
| reduced - raw | moving during cue % | -8.210 | [-11.464, -5.074] | ✗ |
| reduced - raw | wrong direction % | -4.740 | [-7.050, -2.566] | ✓ |
| reduced - raw | latency s | +0.443 | [+0.297, +0.670] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [-0.100, +0.467] |  |
| reduced - raw | RMS jerk | -85.865 | [-106.366, -65.509] | ✓ |

One subject (S022), two held-out runs, simulation only.
