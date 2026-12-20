# Fair comparison and trial-level statistics - S014 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.795 | 95.0 | -3.06 | 31.8 | 0.66 | 44.9 | 13.1 | 7.8 | 10.9 | 1.62 |
| Butterworth, Phase 5 params | 0.786 | 2.1 | -2.37 | 28.8 | 0.65 | 41.3 | 12.6 | 9.3 | 9.2 | 1.86 |
| Butterworth, re-tuned on the same sim logs | 0.783 | 1.2 | -2.26 | 27.9 | 0.65 | 40.0 | 12.1 | 6.8 | 8.0 | 2.15 |
| learned, command history only | 0.732 | 0.2 | -1.70 | 12.7 | 0.45 | 15.7 | 3.0 | 0.0 | 2.7 | 2.58 |
| learned, decoder probs only | 0.790 | 0.3 | -1.86 | 38.2 | 0.63 | 55.0 | 16.8 | 4.4 | 4.6 | 0.90 |
| learned, probs + command (deployed) | 0.719 | 0.3 | -1.80 | 29.9 | 0.86 | 34.9 | 5.1 | 3.4 | 4.6 | 1.94 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.038 | [-0.104, +0.019] |  |
| learned - reduced | correct direction % | -5.220 | [-11.948, +1.539] |  |
| learned - reduced | direction precision | +0.066 | [-0.014, +0.163] |  |
| learned - reduced | moving during cue % | -7.972 | [-16.236, +0.675] |  |
| learned - reduced | wrong direction % | -2.752 | [-9.351, +4.167] |  |
| learned - reduced | latency s | +0.032 | [-0.368, +0.395] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.300, +0.267] |  |
| learned - reduced | RMS jerk | -1.114 | [-8.123, +6.066] |  |
| learned - raw | tracking NRMSE | -0.056 | [-0.129, +0.011] |  |
| learned - raw | correct direction % | -9.004 | [-16.482, -1.640] | ✗ |
| learned - raw | direction precision | +0.087 | [-0.015, +0.196] |  |
| learned - raw | moving during cue % | -13.898 | [-22.697, -4.502] | ✗ |
| learned - raw | wrong direction % | -4.894 | [-11.676, +2.317] |  |
| learned - raw | latency s | +0.476 | [+0.143, +0.787] | ✗ |
| learned - raw | false starts / trial | -0.133 | [-0.400, +0.133] |  |
| learned - raw | RMS jerk | -73.406 | [-88.582, -58.158] | ✓ |
| reduced - raw | tracking NRMSE | -0.017 | [-0.041, +0.004] |  |
| reduced - raw | correct direction % | -3.784 | [-5.780, -1.889] | ✗ |
| reduced - raw | direction precision | +0.018 | [-0.016, +0.057] |  |
| reduced - raw | moving during cue % | -5.926 | [-8.741, -3.392] | ✗ |
| reduced - raw | wrong direction % | -2.142 | [-4.453, -0.052] | ✓ |
| reduced - raw | latency s | +0.414 | [+0.261, +0.655] | ✗ |
| reduced - raw | false starts / trial | -0.133 | [-0.367, +0.100] |  |
| reduced - raw | RMS jerk | -72.292 | [-88.687, -55.873] | ✓ |

One subject (S014), two held-out runs, simulation only.
