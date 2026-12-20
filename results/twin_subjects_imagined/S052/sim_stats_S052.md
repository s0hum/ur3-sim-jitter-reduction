# Fair comparison and trial-level statistics - S052 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.035 | 138.8 | -2.77 | 30.1 | 0.36 | 83.4 | 53.3 | 11.7 | 32.0 | 1.56 |
| Butterworth, Phase 5 params | 0.979 | 1.8 | -2.40 | 28.8 | 0.37 | 78.8 | 50.0 | 15.6 | 26.2 | 0.85 |
| Butterworth, re-tuned on the same sim logs | 0.938 | 0.5 | -2.22 | 26.0 | 0.35 | 74.1 | 48.1 | 10.2 | 18.2 | 0.98 |
| learned, command history only | 1.003 | 9.9 | -2.58 | 38.1 | 0.44 | 86.4 | 48.3 | 20.5 | 44.6 | 0.26 |
| learned, decoder probs only | 1.067 | 7.4 | -2.52 | 33.0 | 0.35 | 90.8 | 57.8 | 11.7 | 24.0 | 1.28 |
| learned, probs + command (deployed) | 1.019 | 9.0 | -2.55 | 39.4 | 0.43 | 91.8 | 52.5 | 15.6 | 34.7 | 0.95 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.013 | [-0.090, +0.110] |  |
| learned - reduced | correct direction % | -2.570 | [-11.917, +7.969] |  |
| learned - reduced | direction precision | -0.069 | [-0.228, +0.103] |  |
| learned - reduced | moving during cue % | -6.665 | [-19.034, +4.446] |  |
| learned - reduced | wrong direction % | -4.095 | [-18.854, +9.602] |  |
| learned - reduced | latency s | +0.453 | [-0.092, +1.053] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.333, +0.600] |  |
| learned - reduced | RMS jerk | +7.697 | [+1.733, +13.948] | ✗ |
| learned - raw | tracking NRMSE | -0.086 | [-0.180, +0.003] |  |
| learned - raw | correct direction % | -7.032 | [-15.618, +3.036] |  |
| learned - raw | direction precision | -0.058 | [-0.191, +0.083] |  |
| learned - raw | moving during cue % | -20.220 | [-33.388, -7.710] | ✗ |
| learned - raw | wrong direction % | -13.188 | [-28.178, +1.907] |  |
| learned - raw | latency s | +0.319 | [-0.396, +0.962] |  |
| learned - raw | false starts / trial | +0.533 | [+0.000, +1.034] |  |
| learned - raw | RMS jerk | -94.625 | [-110.559, -79.480] | ✓ |
| reduced - raw | tracking NRMSE | -0.100 | [-0.143, -0.056] | ✓ |
| reduced - raw | correct direction % | -4.463 | [-7.395, -1.502] | ✗ |
| reduced - raw | direction precision | +0.002 | [-0.062, +0.069] |  |
| reduced - raw | moving during cue % | -13.556 | [-19.735, -7.631] | ✗ |
| reduced - raw | wrong direction % | -9.093 | [-14.540, -3.614] | ✓ |
| reduced - raw | latency s | +0.390 | [+0.041, +0.650] | ✗ |
| reduced - raw | false starts / trial | +0.400 | [+0.000, +0.833] |  |
| reduced - raw | RMS jerk | -102.322 | [-119.486, -86.068] | ✓ |

One subject (S052), two held-out runs, simulation only.
