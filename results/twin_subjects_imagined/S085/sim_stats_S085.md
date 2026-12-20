# Fair comparison and trial-level statistics - S085 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 114.0 | -2.48 | 21.4 | 0.41 | 51.9 | 30.6 | 6.3 | 14.1 | 1.24 |
| Butterworth, Phase 5 params | 0.871 | 1.5 | -2.13 | 20.5 | 0.42 | 46.5 | 26.0 | 13.2 | 12.1 | 1.56 |
| Butterworth, re-tuned on the same sim logs | 0.858 | 0.9 | -2.18 | 19.9 | 0.42 | 44.4 | 24.5 | 10.7 | 9.9 | 1.70 |
| learned, command history only | 0.844 | 0.4 | -2.23 | 18.1 | 0.43 | 41.8 | 23.6 | 8.3 | 7.8 | 2.17 |
| learned, decoder probs only | 0.925 | 0.4 | -2.27 | 27.1 | 0.41 | 64.4 | 37.2 | 9.8 | 9.9 | 2.00 |
| learned, probs + command (deployed) | 0.896 | 0.4 | -2.26 | 25.9 | 0.41 | 60.0 | 34.1 | 9.3 | 9.9 | 2.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.004 | [-0.027, +0.036] |  |
| learned - reduced | correct direction % | +1.352 | [-1.229, +4.460] |  |
| learned - reduced | direction precision | -0.025 | [-0.054, -0.001] | ✗ |
| learned - reduced | moving during cue % | +4.062 | [-1.098, +9.714] |  |
| learned - reduced | wrong direction % | +2.710 | [-1.713, +7.872] |  |
| learned - reduced | latency s | +0.227 | [+0.109, +0.364] | ✗ |
| learned - reduced | false starts / trial | -0.100 | [-0.333, +0.100] |  |
| learned - reduced | RMS jerk | -3.435 | [-9.374, +2.131] |  |
| learned - raw | tracking NRMSE | -0.038 | [-0.081, +0.007] |  |
| learned - raw | correct direction % | -0.649 | [-5.558, +4.497] |  |
| learned - raw | direction precision | -0.002 | [-0.044, +0.036] |  |
| learned - raw | moving during cue % | -4.385 | [-12.251, +4.304] |  |
| learned - raw | wrong direction % | -3.737 | [-10.198, +3.643] |  |
| learned - raw | latency s | +0.698 | [+0.445, +0.952] | ✗ |
| learned - raw | false starts / trial | +0.233 | [-0.100, +0.533] |  |
| learned - raw | RMS jerk | -69.313 | [-90.116, -49.142] | ✓ |
| reduced - raw | tracking NRMSE | -0.042 | [-0.073, -0.013] | ✓ |
| reduced - raw | correct direction % | -2.000 | [-5.150, +1.162] |  |
| reduced - raw | direction precision | +0.025 | [-0.008, +0.067] |  |
| reduced - raw | moving during cue % | -8.447 | [-13.491, -3.266] | ✗ |
| reduced - raw | wrong direction % | -6.447 | [-10.367, -2.623] | ✓ |
| reduced - raw | latency s | +0.472 | [+0.300, +0.638] | ✗ |
| reduced - raw | false starts / trial | +0.333 | [+0.000, +0.700] |  |
| reduced - raw | RMS jerk | -65.878 | [-86.932, -45.621] | ✓ |

One subject (S085), two held-out runs, simulation only.
