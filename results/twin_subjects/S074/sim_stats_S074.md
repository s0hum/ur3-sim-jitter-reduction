# Fair comparison and trial-level statistics - S074 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 149.8 | -2.57 | 36.4 | 0.47 | 76.1 | 39.6 | 10.7 | 33.2 | 1.12 |
| Butterworth, Phase 5 params | 0.922 | 1.2 | -2.19 | 30.5 | 0.45 | 65.1 | 34.7 | 15.1 | 21.3 | 1.47 |
| Butterworth, re-tuned on the same sim logs | 0.909 | 0.5 | -2.17 | 25.2 | 0.43 | 56.3 | 31.1 | 13.7 | 17.0 | 1.82 |
| learned, command history only | 0.988 | 5.0 | -2.47 | 17.0 | 0.26 | 64.4 | 47.5 | 21.0 | 23.0 | 1.89 |
| learned, decoder probs only | 0.853 | 4.2 | -2.27 | 15.7 | 0.37 | 41.1 | 25.4 | 9.8 | 13.1 | 1.98 |
| learned, probs + command (deployed) | 1.056 | 6.4 | -2.57 | 23.5 | 0.29 | 83.6 | 60.1 | 20.5 | 31.3 | 1.91 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.059 | [-0.058, +0.183] |  |
| learned - reduced | correct direction % | -2.777 | [-19.317, +14.018] |  |
| learned - reduced | direction precision | -0.058 | [-0.294, +0.179] |  |
| learned - reduced | moving during cue % | +10.134 | [-4.263, +23.341] |  |
| learned - reduced | wrong direction % | +12.911 | [-4.516, +30.198] |  |
| learned - reduced | latency s | +0.056 | [-0.922, +1.029] |  |
| learned - reduced | false starts / trial | +0.400 | [-0.033, +0.833] |  |
| learned - reduced | RMS jerk | -7.760 | [-16.454, +1.013] |  |
| learned - raw | tracking NRMSE | -0.035 | [-0.135, +0.070] |  |
| learned - raw | correct direction % | -9.222 | [-24.784, +7.150] |  |
| learned - raw | direction precision | -0.064 | [-0.265, +0.128] |  |
| learned - raw | moving during cue % | -6.055 | [-19.000, +6.330] |  |
| learned - raw | wrong direction % | +3.167 | [-12.270, +19.125] |  |
| learned - raw | latency s | +0.387 | [-0.371, +1.126] |  |
| learned - raw | false starts / trial | +0.567 | [+0.167, +0.967] | ✗ |
| learned - raw | RMS jerk | -121.076 | [-134.175, -107.816] | ✓ |
| reduced - raw | tracking NRMSE | -0.094 | [-0.162, -0.032] | ✓ |
| reduced - raw | correct direction % | -6.445 | [-12.712, +0.868] |  |
| reduced - raw | direction precision | -0.004 | [-0.082, +0.076] |  |
| reduced - raw | moving during cue % | -16.189 | [-24.838, -7.716] | ✗ |
| reduced - raw | wrong direction % | -9.743 | [-16.257, -3.308] | ✓ |
| reduced - raw | latency s | +0.742 | [+0.455, +0.979] | ✗ |
| reduced - raw | false starts / trial | +0.167 | [-0.167, +0.467] |  |
| reduced - raw | RMS jerk | -113.317 | [-126.990, -99.839] | ✓ |

One subject (S074), two held-out runs, simulation only.
