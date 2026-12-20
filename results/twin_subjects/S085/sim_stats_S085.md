# Fair comparison and trial-level statistics - S085 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.829 | 115.6 | -3.32 | 24.2 | 0.48 | 44.2 | 20.0 | 10.2 | 19.6 | 1.75 |
| Butterworth, Phase 5 params | 0.791 | 1.5 | -2.25 | 22.7 | 0.49 | 39.2 | 16.5 | 10.2 | 12.6 | 2.13 |
| Butterworth, re-tuned on the same sim logs | 0.781 | 0.9 | -2.17 | 21.9 | 0.49 | 37.8 | 15.9 | 10.7 | 11.9 | 2.21 |
| learned, command history only | 1.103 | 8.8 | -2.64 | 31.8 | 0.33 | 94.4 | 62.6 | 21.0 | 29.3 | 1.68 |
| learned, decoder probs only | 1.038 | 6.8 | -2.54 | 40.8 | 0.42 | 97.8 | 57.0 | 19.0 | 17.0 | 2.03 |
| learned, probs + command (deployed) | 1.048 | 8.6 | -2.60 | 37.2 | 0.39 | 95.2 | 58.1 | 21.5 | 24.7 | 1.01 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.169 | [+0.098, +0.240] | ✗ |
| learned - reduced | correct direction % | +9.976 | [+3.293, +17.383] | ✓ |
| learned - reduced | direction precision | -0.105 | [-0.225, -0.004] | ✗ |
| learned - reduced | moving during cue % | +44.254 | [+31.051, +57.418] | ✓ |
| learned - reduced | wrong direction % | +34.278 | [+21.498, +47.748] | ✗ |
| learned - reduced | latency s | -0.727 | [-1.213, -0.290] | ✓ |
| learned - reduced | false starts / trial | +0.600 | [+0.267, +0.933] | ✗ |
| learned - reduced | RMS jerk | +17.519 | [+7.752, +26.749] | ✗ |
| learned - raw | tracking NRMSE | +0.127 | [+0.051, +0.202] | ✗ |
| learned - raw | correct direction % | +5.791 | [-1.322, +12.983] |  |
| learned - raw | direction precision | -0.107 | [-0.241, +0.007] |  |
| learned - raw | moving during cue % | +35.197 | [+21.583, +48.828] | ✓ |
| learned - raw | wrong direction % | +29.406 | [+15.434, +43.964] | ✗ |
| learned - raw | latency s | -0.360 | [-0.803, +0.005] |  |
| learned - raw | false starts / trial | +0.700 | [+0.400, +1.033] | ✗ |
| learned - raw | RMS jerk | -61.918 | [-82.354, -41.395] | ✓ |
| reduced - raw | tracking NRMSE | -0.042 | [-0.080, -0.009] | ✓ |
| reduced - raw | correct direction % | -4.185 | [-6.947, -1.533] | ✗ |
| reduced - raw | direction precision | +0.024 | [-0.045, +0.110] |  |
| reduced - raw | moving during cue % | -9.057 | [-14.869, -3.748] | ✗ |
| reduced - raw | wrong direction % | -4.872 | [-10.458, -0.050] | ✓ |
| reduced - raw | latency s | +0.354 | [+0.197, +0.529] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.233, +0.467] |  |
| reduced - raw | RMS jerk | -79.437 | [-97.759, -62.165] | ✓ |

One subject (S085), two held-out runs, simulation only.
