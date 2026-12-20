# Fair comparison and trial-level statistics - S095 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 132.7 | -3.62 | 14.5 | 0.33 | 45.3 | 30.8 | 13.5 | 23.4 | 0.62 |
| Butterworth, Phase 5 params | 0.927 | 1.7 | -2.51 | 11.3 | 0.32 | 38.4 | 27.1 | 14.0 | 13.1 | 1.39 |
| Butterworth, re-tuned on the same sim logs | 0.930 | 1.4 | -2.15 | 11.8 | 0.33 | 40.3 | 28.5 | 12.1 | 13.1 | 1.68 |
| learned, command history only | 0.731 | 0.6 | -1.81 | 5.8 | 0.44 | 12.7 | 6.9 | 5.1 | 2.9 | 1.34 |
| learned, decoder probs only | 0.831 | 0.7 | -2.10 | 23.7 | 0.59 | 39.3 | 15.6 | 12.6 | 5.7 | 0.34 |
| learned, probs + command (deployed) | 0.902 | 0.8 | -2.36 | 24.9 | 0.53 | 46.7 | 21.9 | 14.5 | 7.9 | 0.47 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.041 | [-0.160, +0.062] |  |
| learned - reduced | correct direction % | +7.769 | [-2.113, +18.178] |  |
| learned - reduced | direction precision | +0.150 | [-0.107, +0.417] |  |
| learned - reduced | moving during cue % | +2.164 | [-10.558, +14.454] |  |
| learned - reduced | wrong direction % | -5.605 | [-17.900, +5.540] |  |
| learned - reduced | latency s | +0.083 | [-0.294, +0.597] |  |
| learned - reduced | false starts / trial | +0.400 | [+0.033, +0.767] | ✗ |
| learned - reduced | RMS jerk | -5.621 | [-13.796, +2.125] |  |
| learned - raw | tracking NRMSE | -0.108 | [-0.221, -0.007] | ✓ |
| learned - raw | correct direction % | +3.094 | [-7.444, +14.278] |  |
| learned - raw | direction precision | +0.184 | [-0.031, +0.412] |  |
| learned - raw | moving during cue % | -9.038 | [-22.786, +4.396] |  |
| learned - raw | wrong direction % | -12.132 | [-23.671, -1.374] | ✓ |
| learned - raw | latency s | +0.206 | [-0.482, +0.798] |  |
| learned - raw | false starts / trial | +0.100 | [-0.333, +0.500] |  |
| learned - raw | RMS jerk | -101.457 | [-118.680, -83.269] | ✓ |
| reduced - raw | tracking NRMSE | -0.066 | [-0.095, -0.036] | ✓ |
| reduced - raw | correct direction % | -4.675 | [-8.282, -1.329] | ✗ |
| reduced - raw | direction precision | +0.008 | [-0.077, +0.090] |  |
| reduced - raw | moving during cue % | -11.202 | [-16.496, -5.960] | ✗ |
| reduced - raw | wrong direction % | -6.528 | [-10.816, -2.088] | ✓ |
| reduced - raw | latency s | +0.024 | [-0.700, +0.622] |  |
| reduced - raw | false starts / trial | -0.300 | [-0.633, +0.033] |  |
| reduced - raw | RMS jerk | -95.836 | [-113.471, -77.859] | ✓ |

One subject (S095), two held-out runs, simulation only.
