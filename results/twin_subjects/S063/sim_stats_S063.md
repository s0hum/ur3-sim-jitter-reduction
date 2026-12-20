# Fair comparison and trial-level statistics - S063 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 148.4 | -3.11 | 8.3 | 0.23 | 42.3 | 34.0 | 10.7 | 29.6 | 2.25 |
| Butterworth, Phase 5 params | 0.880 | 1.9 | -2.45 | 6.0 | 0.22 | 32.8 | 26.8 | 15.6 | 15.8 | 2.30 |
| Butterworth, re-tuned on the same sim logs | 0.886 | 0.9 | -2.94 | 5.3 | 0.21 | 31.7 | 26.4 | 9.3 | 13.3 | 2.62 |
| learned, command history only | 0.728 | 0.2 | -1.77 | 0.0 | 0.00 | 4.5 | 4.5 | 2.4 | 0.0 | nan |
| learned, decoder probs only | 0.859 | 0.3 | -2.07 | 14.5 | 0.28 | 41.9 | 27.4 | 4.9 | 4.4 | 2.23 |
| learned, probs + command (deployed) | 0.936 | 0.4 | -2.20 | 13.7 | 0.26 | 46.1 | 32.4 | 11.7 | 8.7 | 1.81 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.077 | [-0.176, +0.026] |  |
| learned - reduced | correct direction % | +3.217 | [-5.984, +11.946] |  |
| learned - reduced | direction precision | -0.033 | [-0.450, +0.384] |  |
| learned - reduced | moving during cue % | -8.889 | [-23.924, +5.949] |  |
| learned - reduced | wrong direction % | -12.106 | [-25.951, +1.107] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.400, +0.200] |  |
| learned - reduced | RMS jerk | -4.456 | [-15.325, +6.481] |  |
| learned - raw | tracking NRMSE | -0.138 | [-0.222, -0.054] | ✓ |
| learned - raw | correct direction % | +1.331 | [-7.379, +9.767] |  |
| learned - raw | direction precision | -0.078 | [-0.385, +0.238] |  |
| learned - raw | moving during cue % | -19.751 | [-35.597, -4.221] | ✗ |
| learned - raw | wrong direction % | -21.082 | [-35.325, -7.426] | ✓ |
| learned - raw | latency s | -0.273 | [-1.740, +2.420] |  |
| learned - raw | false starts / trial | -0.233 | [-0.700, +0.200] |  |
| learned - raw | RMS jerk | -115.574 | [-138.621, -92.790] | ✓ |
| reduced - raw | tracking NRMSE | -0.061 | [-0.105, -0.023] | ✓ |
| reduced - raw | correct direction % | -1.886 | [-6.325, +4.110] |  |
| reduced - raw | direction precision | -0.018 | [-0.066, +0.033] |  |
| reduced - raw | moving during cue % | -10.862 | [-17.230, -3.264] | ✗ |
| reduced - raw | wrong direction % | -8.976 | [-13.835, -4.018] | ✓ |
| reduced - raw | latency s | +0.815 | [+0.270, +1.215] | ✗ |
| reduced - raw | false starts / trial | -0.133 | [-0.633, +0.300] |  |
| reduced - raw | RMS jerk | -111.118 | [-132.076, -90.125] | ✓ |

One subject (S063), two held-out runs, simulation only.
