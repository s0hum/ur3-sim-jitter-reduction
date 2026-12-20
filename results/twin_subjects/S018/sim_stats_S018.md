# Fair comparison and trial-level statistics - S018 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 152.6 | -3.21 | 26.5 | 0.47 | 57.1 | 30.6 | 11.2 | 32.0 | 0.56 |
| Butterworth, Phase 5 params | 0.883 | 3.5 | -3.03 | 23.9 | 0.51 | 48.0 | 24.1 | 18.5 | 25.9 | 0.75 |
| Butterworth, re-tuned on the same sim logs | 0.839 | 1.2 | -2.68 | 22.2 | 0.54 | 42.1 | 19.9 | 14.6 | 15.8 | 1.03 |
| learned, command history only | 0.778 | 0.7 | -2.04 | 15.1 | 0.56 | 26.4 | 11.2 | 9.8 | 6.8 | 1.48 |
| learned, decoder probs only | 0.862 | 0.7 | -2.14 | 35.0 | 0.49 | 62.2 | 27.2 | 8.8 | 7.0 | 1.11 |
| learned, probs + command (deployed) | 0.847 | 0.8 | -2.08 | 34.8 | 0.49 | 63.1 | 28.4 | 9.8 | 8.7 | 1.03 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.044 | [-0.122, +0.036] |  |
| learned - reduced | correct direction % | +3.194 | [-7.844, +15.442] |  |
| learned - reduced | direction precision | -0.005 | [-0.187, +0.179] |  |
| learned - reduced | moving during cue % | +6.284 | [-6.138, +20.062] |  |
| learned - reduced | wrong direction % | +3.090 | [-5.948, +13.499] |  |
| learned - reduced | latency s | +0.175 | [-0.333, +0.595] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.700, -0.100] | ✓ |
| learned - reduced | RMS jerk | -4.577 | [-14.395, +5.102] |  |
| learned - raw | tracking NRMSE | -0.141 | [-0.243, -0.034] | ✓ |
| learned - raw | correct direction % | +1.226 | [-11.702, +15.229] |  |
| learned - raw | direction precision | +0.028 | [-0.175, +0.234] |  |
| learned - raw | moving during cue % | -7.561 | [-23.219, +9.510] |  |
| learned - raw | wrong direction % | -8.787 | [-21.117, +4.624] |  |
| learned - raw | latency s | +0.442 | [-0.078, +0.910] |  |
| learned - raw | false starts / trial | -0.167 | [-0.567, +0.200] |  |
| learned - raw | RMS jerk | -116.743 | [-134.537, -97.561] | ✓ |
| reduced - raw | tracking NRMSE | -0.097 | [-0.136, -0.057] | ✓ |
| reduced - raw | correct direction % | -1.968 | [-5.663, +2.200] |  |
| reduced - raw | direction precision | +0.034 | [-0.034, +0.096] |  |
| reduced - raw | moving during cue % | -13.845 | [-19.926, -7.910] | ✗ |
| reduced - raw | wrong direction % | -11.876 | [-16.199, -7.756] | ✓ |
| reduced - raw | latency s | +0.393 | [+0.234, +0.534] | ✗ |
| reduced - raw | false starts / trial | +0.233 | [-0.133, +0.600] |  |
| reduced - raw | RMS jerk | -112.165 | [-129.211, -94.838] | ✓ |

One subject (S018), two held-out runs, simulation only.
