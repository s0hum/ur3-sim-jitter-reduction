# Fair comparison and trial-level statistics - S034 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 115.2 | -2.62 | 33.3 | 0.50 | 65.1 | 31.8 | 10.7 | 21.3 | 1.44 |
| Butterworth, Phase 5 params | 0.872 | 2.5 | -2.30 | 32.2 | 0.49 | 63.6 | 31.4 | 14.1 | 19.6 | 1.42 |
| Butterworth, re-tuned on the same sim logs | 0.850 | 0.9 | -2.07 | 30.8 | 0.49 | 61.3 | 30.6 | 11.7 | 15.8 | 0.59 |
| learned, command history only | 0.777 | 0.3 | -1.88 | 18.5 | 0.47 | 34.1 | 15.7 | 6.8 | 6.5 | 1.81 |
| learned, decoder probs only | 0.848 | 0.3 | -2.12 | 37.1 | 0.69 | 52.5 | 15.5 | 7.8 | 6.5 | 1.66 |
| learned, probs + command (deployed) | 0.860 | 0.4 | -2.27 | 37.5 | 0.64 | 57.2 | 19.7 | 8.8 | 9.5 | 1.63 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.082 | [-0.172, +0.011] |  |
| learned - reduced | correct direction % | +5.712 | [-6.691, +17.748] |  |
| learned - reduced | direction precision | +0.222 | [+0.037, +0.412] | ✓ |
| learned - reduced | moving during cue % | -8.496 | [-23.363, +5.956] |  |
| learned - reduced | wrong direction % | -14.208 | [-26.232, -3.252] | ✓ |
| learned - reduced | latency s | +0.439 | [-0.470, +1.306] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.733, +0.100] |  |
| learned - reduced | RMS jerk | -13.201 | [-21.504, -4.790] | ✓ |
| learned - raw | tracking NRMSE | -0.104 | [-0.201, -0.005] | ✓ |
| learned - raw | correct direction % | +2.021 | [-10.227, +13.923] |  |
| learned - raw | direction precision | +0.177 | [-0.002, +0.352] |  |
| learned - raw | moving during cue % | -15.640 | [-30.671, -1.222] | ✗ |
| learned - raw | wrong direction % | -17.660 | [-29.640, -6.292] | ✓ |
| learned - raw | latency s | +0.241 | [-0.500, +0.934] |  |
| learned - raw | false starts / trial | -0.200 | [-0.500, +0.067] |  |
| learned - raw | RMS jerk | -88.441 | [-104.612, -71.169] | ✓ |
| reduced - raw | tracking NRMSE | -0.022 | [-0.047, +0.003] |  |
| reduced - raw | correct direction % | -3.691 | [-6.666, -0.451] | ✗ |
| reduced - raw | direction precision | -0.038 | [-0.114, +0.030] |  |
| reduced - raw | moving during cue % | -7.144 | [-11.619, -2.766] | ✗ |
| reduced - raw | wrong direction % | -3.453 | [-6.771, -0.445] | ✓ |
| reduced - raw | latency s | +0.239 | [-0.094, +0.530] |  |
| reduced - raw | false starts / trial | +0.100 | [-0.267, +0.500] |  |
| reduced - raw | RMS jerk | -75.240 | [-90.798, -59.249] | ✓ |

One subject (S034), two held-out runs, simulation only.
