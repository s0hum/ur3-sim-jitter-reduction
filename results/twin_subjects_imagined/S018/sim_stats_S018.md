# Fair comparison and trial-level statistics - S018 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 139.4 | -2.95 | 8.3 | 0.22 | 52.6 | 44.3 | 13.2 | 20.6 | 2.43 |
| Butterworth, Phase 5 params | 0.916 | 0.8 | -2.14 | 6.9 | 0.28 | 41.1 | 34.2 | 11.7 | 12.1 | 2.21 |
| Butterworth, re-tuned on the same sim logs | 0.901 | 1.1 | -2.11 | 6.4 | 0.26 | 40.5 | 34.1 | 13.7 | 12.1 | 2.01 |
| learned, command history only | 0.902 | 0.6 | -2.23 | 5.5 | 0.22 | 41.2 | 35.7 | 14.6 | 12.1 | 2.84 |
| learned, decoder probs only | 0.935 | 0.5 | -2.15 | 10.7 | 0.30 | 50.2 | 39.5 | 14.1 | 9.7 | 1.73 |
| learned, probs + command (deployed) | 0.919 | 0.5 | -2.17 | 6.5 | 0.25 | 39.9 | 33.5 | 10.2 | 10.2 | 3.23 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.021 | [-0.041, +0.082] |  |
| learned - reduced | correct direction % | -0.283 | [-3.867, +3.601] |  |
| learned - reduced | direction precision | +0.000 | [-0.300, +0.300] |  |
| learned - reduced | moving during cue % | +1.109 | [-11.403, +12.833] |  |
| learned - reduced | wrong direction % | +1.392 | [-11.292, +13.473] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.167 | [-0.133, +0.467] |  |
| learned - reduced | RMS jerk | -6.589 | [-15.233, +1.799] |  |
| learned - raw | tracking NRMSE | -0.097 | [-0.176, -0.015] | ✓ |
| learned - raw | correct direction % | -6.844 | [-13.424, -0.692] | ✗ |
| learned - raw | direction precision | -0.081 | [-0.323, +0.169] |  |
| learned - raw | moving during cue % | -26.473 | [-36.476, -17.233] | ✗ |
| learned - raw | wrong direction % | -19.629 | [-30.755, -8.922] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.200 | [-0.600, +0.200] |  |
| learned - raw | RMS jerk | -113.837 | [-132.948, -94.145] | ✓ |
| reduced - raw | tracking NRMSE | -0.118 | [-0.162, -0.075] | ✓ |
| reduced - raw | correct direction % | -6.560 | [-11.366, -2.513] | ✗ |
| reduced - raw | direction precision | +0.021 | [-0.055, +0.102] |  |
| reduced - raw | moving during cue % | -27.582 | [-36.750, -18.022] | ✗ |
| reduced - raw | wrong direction % | -21.022 | [-29.779, -12.101] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.367 | [-0.867, +0.100] |  |
| reduced - raw | RMS jerk | -107.248 | [-122.857, -91.376] | ✓ |

One subject (S018), two held-out runs, simulation only.
