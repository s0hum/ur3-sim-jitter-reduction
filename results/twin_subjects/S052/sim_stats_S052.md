# Fair comparison and trial-level statistics - S052 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 134.8 | -2.52 | 13.0 | 0.18 | 65.2 | 52.2 | 7.8 | 25.0 | 1.63 |
| Butterworth, Phase 5 params | 0.937 | 1.7 | -2.11 | 12.3 | 0.19 | 55.6 | 43.3 | 11.7 | 17.0 | 2.27 |
| Butterworth, re-tuned on the same sim logs | 0.921 | 1.0 | -2.01 | 12.2 | 0.20 | 52.8 | 40.6 | 11.2 | 16.0 | 2.37 |
| learned, command history only | 0.725 | 0.1 | -2.13 | 0.0 | 0.00 | 0.4 | 0.4 | 1.5 | 0.0 | nan |
| learned, decoder probs only | 0.695 | 0.1 | -1.80 | 7.7 | 0.48 | 11.8 | 4.1 | 1.5 | 2.7 | 1.78 |
| learned, probs + command (deployed) | 0.724 | 0.2 | -1.90 | 13.8 | 0.57 | 24.4 | 10.6 | 3.4 | 4.1 | 1.26 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.200 | [-0.281, -0.114] | ✓ |
| learned - reduced | correct direction % | -2.681 | [-12.953, +8.103] |  |
| learned - reduced | direction precision | +0.308 | [+0.065, +0.553] | ✓ |
| learned - reduced | moving during cue % | -35.387 | [-47.146, -23.703] | ✗ |
| learned - reduced | wrong direction % | -32.706 | [-43.640, -22.013] | ✓ |
| learned - reduced | latency s | +1.008 | [+0.288, +1.728] | ✗ |
| learned - reduced | false starts / trial | -0.400 | [-0.767, -0.067] | ✓ |
| learned - reduced | RMS jerk | -2.817 | [-9.337, +3.611] |  |
| learned - raw | tracking NRMSE | -0.263 | [-0.340, -0.180] | ✓ |
| learned - raw | correct direction % | -3.445 | [-13.849, +7.675] |  |
| learned - raw | direction precision | +0.321 | [+0.086, +0.559] | ✓ |
| learned - raw | moving during cue % | -47.833 | [-59.870, -35.513] | ✗ |
| learned - raw | wrong direction % | -44.388 | [-55.183, -33.436] | ✓ |
| learned - raw | latency s | +0.700 | [-0.433, +1.740] |  |
| learned - raw | false starts / trial | -0.200 | [-0.567, +0.133] |  |
| learned - raw | RMS jerk | -113.291 | [-131.439, -95.479] | ✓ |
| reduced - raw | tracking NRMSE | -0.063 | [-0.087, -0.043] | ✓ |
| reduced - raw | correct direction % | -0.764 | [-2.463, +0.999] |  |
| reduced - raw | direction precision | +0.019 | [-0.013, +0.057] |  |
| reduced - raw | moving during cue % | -12.447 | [-16.790, -8.297] | ✗ |
| reduced - raw | wrong direction % | -11.682 | [-15.288, -8.310] | ✓ |
| reduced - raw | latency s | +0.386 | [+0.268, +0.520] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [-0.067, +0.467] |  |
| reduced - raw | RMS jerk | -110.473 | [-129.406, -92.205] | ✓ |

One subject (S052), two held-out runs, simulation only.
