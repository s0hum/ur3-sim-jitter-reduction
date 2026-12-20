# Fair comparison and trial-level statistics - S089 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 0.997).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.869 | 130.0 | -2.79 | 20.8 | 0.41 | 49.5 | 28.7 | 6.4 | 19.4 | 2.50 |
| Butterworth, Phase 5 params | 0.825 | 1.7 | -2.10 | 17.8 | 0.42 | 39.6 | 21.8 | 14.8 | 13.3 | 1.03 |
| Butterworth, re-tuned on the same sim logs | 0.825 | 1.7 | -2.10 | 17.8 | 0.42 | 39.6 | 21.8 | 14.8 | 13.3 | 1.03 |
| learned, command history only | 0.776 | 0.6 | -2.03 | 12.0 | 0.40 | 24.7 | 12.7 | 5.4 | 6.1 | 2.58 |
| learned, decoder probs only | 0.779 | 0.7 | -1.85 | 22.0 | 0.44 | 48.7 | 26.7 | 2.0 | 4.8 | 1.04 |
| learned, probs + command (deployed) | 0.800 | 0.7 | -1.99 | 22.1 | 0.42 | 54.8 | 32.6 | 4.9 | 7.0 | 1.47 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.087 | [-0.137, -0.037] | ✓ |
| learned - reduced | correct direction % | +3.070 | [-1.304, +7.791] |  |
| learned - reduced | direction precision | +0.053 | [-0.016, +0.130] |  |
| learned - reduced | moving during cue % | -2.126 | [-8.525, +4.531] |  |
| learned - reduced | wrong direction % | -5.196 | [-10.808, +0.292] |  |
| learned - reduced | latency s | +0.180 | [+0.046, +0.360] | ✗ |
| learned - reduced | false starts / trial | -0.867 | [-1.233, -0.500] | ✓ |
| learned - reduced | RMS jerk | -4.063 | [-11.376, +3.079] |  |
| learned - raw | tracking NRMSE | -0.113 | [-0.172, -0.054] | ✓ |
| learned - raw | correct direction % | +0.195 | [-5.089, +5.625] |  |
| learned - raw | direction precision | +0.093 | [+0.006, +0.196] | ✓ |
| learned - raw | moving during cue % | -11.419 | [-19.131, -3.392] | ✗ |
| learned - raw | wrong direction % | -11.614 | [-18.052, -5.356] | ✓ |
| learned - raw | latency s | +0.332 | [-0.251, +0.722] |  |
| learned - raw | false starts / trial | -0.267 | [-0.500, -0.067] | ✓ |
| learned - raw | RMS jerk | -94.905 | [-112.227, -77.976] | ✓ |
| reduced - raw | tracking NRMSE | -0.026 | [-0.048, -0.004] | ✓ |
| reduced - raw | correct direction % | -2.875 | [-4.533, -1.260] | ✗ |
| reduced - raw | direction precision | +0.003 | [-0.012, +0.021] |  |
| reduced - raw | moving during cue % | -9.293 | [-13.158, -5.830] | ✗ |
| reduced - raw | wrong direction % | -6.418 | [-10.372, -3.052] | ✓ |
| reduced - raw | latency s | +0.157 | [-0.392, +0.460] |  |
| reduced - raw | false starts / trial | +0.600 | [+0.267, +0.967] | ✗ |
| reduced - raw | RMS jerk | -90.842 | [-108.649, -73.299] | ✓ |

One subject (S089), two held-out runs, simulation only.
