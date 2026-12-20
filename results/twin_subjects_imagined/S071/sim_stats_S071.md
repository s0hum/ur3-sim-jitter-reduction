# Fair comparison and trial-level statistics - S071 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.915 | 118.0 | -2.87 | 15.5 | 0.34 | 45.5 | 30.1 | 13.5 | 18.8 | 1.56 |
| Butterworth, Phase 5 params | 0.864 | 0.9 | -1.95 | 13.7 | 0.33 | 40.7 | 27.0 | 11.2 | 11.2 | 2.06 |
| Butterworth, re-tuned on the same sim logs | 0.841 | 0.4 | -1.87 | 12.7 | 0.35 | 35.6 | 22.9 | 11.2 | 9.5 | 2.13 |
| learned, command history only | 0.918 | 4.1 | -2.50 | 14.7 | 0.31 | 48.9 | 34.2 | 13.5 | 14.1 | 2.03 |
| learned, decoder probs only | 1.029 | 5.2 | -2.55 | 13.4 | 0.20 | 66.2 | 52.9 | 14.0 | 12.9 | 0.30 |
| learned, probs + command (deployed) | 0.985 | 5.5 | -2.46 | 16.6 | 0.25 | 63.9 | 47.3 | 20.1 | 14.1 | 0.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.019 | [-0.093, +0.053] |  |
| learned - reduced | correct direction % | -5.556 | [-14.160, +3.169] |  |
| learned - reduced | direction precision | -0.108 | [-0.303, +0.100] |  |
| learned - reduced | moving during cue % | -9.394 | [-20.790, +1.528] |  |
| learned - reduced | wrong direction % | -3.838 | [-13.808, +5.334] |  |
| learned - reduced | latency s | -0.880 | [-1.808, -0.252] | ✓ |
| learned - reduced | false starts / trial | -0.033 | [-0.333, +0.267] |  |
| learned - reduced | RMS jerk | +3.194 | [-4.416, +10.672] |  |
| learned - raw | tracking NRMSE | -0.062 | [-0.133, +0.006] |  |
| learned - raw | correct direction % | -7.442 | [-16.081, +1.684] |  |
| learned - raw | direction precision | -0.119 | [-0.329, +0.090] |  |
| learned - raw | moving during cue % | -14.533 | [-26.085, -2.738] | ✗ |
| learned - raw | wrong direction % | -7.091 | [-15.702, +1.521] |  |
| learned - raw | latency s | -0.410 | [-1.460, +0.180] |  |
| learned - raw | false starts / trial | -0.267 | [-0.733, +0.200] |  |
| learned - raw | RMS jerk | -85.827 | [-100.500, -69.838] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.080, -0.008] | ✓ |
| reduced - raw | correct direction % | -1.886 | [-5.018, +1.112] |  |
| reduced - raw | direction precision | +0.031 | [-0.057, +0.146] |  |
| reduced - raw | moving during cue % | -5.139 | [-10.294, -0.037] | ✗ |
| reduced - raw | wrong direction % | -3.254 | [-9.056, +2.224] |  |
| reduced - raw | latency s | +0.660 | [+0.466, +0.844] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.567, +0.100] |  |
| reduced - raw | RMS jerk | -89.020 | [-103.472, -73.071] | ✓ |

One subject (S071), two held-out runs, simulation only.
