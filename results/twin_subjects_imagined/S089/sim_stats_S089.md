# Fair comparison and trial-level statistics - S089 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 146.0 | -3.38 | 18.2 | 0.32 | 56.3 | 38.2 | 13.3 | 27.6 | 0.88 |
| Butterworth, Phase 5 params | 0.938 | 3.3 | -2.64 | 18.0 | 0.34 | 51.2 | 33.2 | 21.7 | 23.8 | 1.01 |
| Butterworth, re-tuned on the same sim logs | 0.923 | 1.9 | -2.53 | 18.0 | 0.35 | 50.1 | 32.2 | 14.3 | 18.9 | 0.95 |
| learned, command history only | 1.066 | 10.2 | -2.87 | 10.5 | 0.18 | 56.3 | 45.8 | 30.6 | 35.4 | 0.89 |
| learned, decoder probs only | 0.952 | 6.4 | -2.60 | 12.4 | 0.20 | 60.3 | 47.9 | 10.4 | 10.4 | 1.11 |
| learned, probs + command (deployed) | 0.934 | 7.5 | -2.95 | 12.1 | 0.21 | 56.2 | 44.0 | 11.8 | 17.0 | 1.12 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.029 | [-0.123, +0.070] |  |
| learned - reduced | correct direction % | -10.022 | [-20.306, -0.409] | ✗ |
| learned - reduced | direction precision | -0.264 | [-0.530, -0.013] | ✗ |
| learned - reduced | moving during cue % | -4.754 | [-22.795, +13.388] |  |
| learned - reduced | wrong direction % | +5.268 | [-8.083, +19.311] |  |
| learned - reduced | latency s | +0.087 | [-0.720, +1.140] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.500, +0.100] |  |
| learned - reduced | RMS jerk | -7.162 | [-15.093, +1.181] |  |
| learned - raw | tracking NRMSE | -0.140 | [-0.239, -0.037] | ✓ |
| learned - raw | correct direction % | -10.423 | [-19.670, -1.254] | ✗ |
| learned - raw | direction precision | +0.047 | [-0.146, +0.261] |  |
| learned - raw | moving during cue % | -24.750 | [-41.187, -7.587] | ✗ |
| learned - raw | wrong direction % | -14.327 | [-28.689, +1.207] |  |
| learned - raw | latency s | +0.807 | [+0.000, +2.360] |  |
| learned - raw | false starts / trial | -0.500 | [-0.867, -0.133] | ✓ |
| learned - raw | RMS jerk | -115.925 | [-134.727, -97.162] | ✓ |
| reduced - raw | tracking NRMSE | -0.111 | [-0.159, -0.065] | ✓ |
| reduced - raw | correct direction % | -0.401 | [-5.487, +4.564] |  |
| reduced - raw | direction precision | +0.133 | [+0.013, +0.263] | ✓ |
| reduced - raw | moving during cue % | -19.996 | [-28.939, -11.095] | ✗ |
| reduced - raw | wrong direction % | -19.595 | [-26.520, -12.672] | ✓ |
| reduced - raw | latency s | +0.378 | [-0.630, +1.088] |  |
| reduced - raw | false starts / trial | -0.300 | [-0.667, +0.100] |  |
| reduced - raw | RMS jerk | -108.764 | [-128.208, -89.366] | ✓ |

One subject (S089), two held-out runs, simulation only.
