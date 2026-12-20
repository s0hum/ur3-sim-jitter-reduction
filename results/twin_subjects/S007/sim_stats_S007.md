# Fair comparison and trial-level statistics - S007 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.788 | 100.0 | -2.56 | 48.7 | 0.71 | 70.7 | 22.0 | 8.9 | 16.2 | 1.62 |
| Butterworth, Phase 5 params | 0.780 | 1.3 | -2.16 | 44.5 | 0.69 | 66.4 | 21.9 | 6.1 | 15.0 | 1.99 |
| Butterworth, re-tuned on the same sim logs | 0.777 | 0.8 | -2.09 | 42.1 | 0.68 | 63.9 | 21.8 | 5.1 | 14.6 | 2.13 |
| learned, command history only | 0.799 | 0.3 | -1.95 | 35.2 | 0.67 | 54.3 | 19.1 | 3.7 | 10.0 | 2.55 |
| learned, decoder probs only | 0.673 | 0.3 | -2.09 | 63.6 | 0.87 | 73.9 | 10.3 | 8.4 | 7.9 | 0.50 |
| learned, probs + command (deployed) | 0.688 | 0.4 | -2.08 | 59.5 | 0.85 | 70.8 | 11.3 | 9.3 | 9.5 | 0.35 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.093 | [-0.176, -0.009] | ✓ |
| learned - reduced | correct direction % | +16.379 | [+5.013, +28.037] | ✓ |
| learned - reduced | direction precision | +0.084 | [-0.050, +0.215] |  |
| learned - reduced | moving during cue % | +12.524 | [+1.880, +23.656] | ✓ |
| learned - reduced | wrong direction % | -3.855 | [-11.158, +3.537] |  |
| learned - reduced | latency s | -0.731 | [-1.299, -0.178] | ✓ |
| learned - reduced | false starts / trial | +0.000 | [-0.300, +0.267] |  |
| learned - reduced | RMS jerk | +4.589 | [-3.779, +12.766] |  |
| learned - raw | tracking NRMSE | -0.120 | [-0.215, -0.029] | ✓ |
| learned - raw | correct direction % | +6.638 | [-5.182, +18.498] |  |
| learned - raw | direction precision | +0.096 | [-0.031, +0.213] |  |
| learned - raw | moving during cue % | -2.278 | [-12.231, +8.414] |  |
| learned - raw | wrong direction % | -8.916 | [-17.225, -0.684] | ✓ |
| learned - raw | latency s | -0.343 | [-0.889, +0.165] |  |
| learned - raw | false starts / trial | +0.033 | [-0.233, +0.267] |  |
| learned - raw | RMS jerk | -79.175 | [-89.627, -68.817] | ✓ |
| reduced - raw | tracking NRMSE | -0.026 | [-0.057, +0.002] |  |
| reduced - raw | correct direction % | -9.741 | [-13.062, -6.567] | ✗ |
| reduced - raw | direction precision | +0.005 | [-0.027, +0.040] |  |
| reduced - raw | moving during cue % | -14.802 | [-19.895, -10.474] | ✗ |
| reduced - raw | wrong direction % | -5.061 | [-9.675, -1.487] | ✓ |
| reduced - raw | latency s | +0.428 | [+0.320, +0.553] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.333] |  |
| reduced - raw | RMS jerk | -83.764 | [-94.365, -73.691] | ✓ |

One subject (S007), two held-out runs, simulation only.
