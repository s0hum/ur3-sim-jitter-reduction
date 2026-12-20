# Fair comparison and trial-level statistics - S039 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.138 | 152.0 | -2.74 | 14.5 | 0.18 | 78.2 | 63.7 | 17.1 | 33.7 | 1.75 |
| Butterworth, Phase 5 params | 1.033 | 0.5 | -2.10 | 12.0 | 0.18 | 68.3 | 56.2 | 12.7 | 17.0 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 1.033 | 0.5 | -2.10 | 12.0 | 0.18 | 68.3 | 56.2 | 12.7 | 17.0 | 0.00 |
| learned, command history only | 0.766 | 0.3 | -2.02 | 2.7 | 0.29 | 8.1 | 5.4 | 3.4 | 1.9 | 2.19 |
| learned, decoder probs only | 0.973 | 0.3 | -1.91 | 13.3 | 0.27 | 52.7 | 39.4 | 4.9 | 4.1 | 0.15 |
| learned, probs + command (deployed) | 0.980 | 0.4 | -2.18 | 13.1 | 0.23 | 57.7 | 44.6 | 6.8 | 6.5 | 0.23 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.029 | [-0.131, +0.074] |  |
| learned - reduced | correct direction % | -4.781 | [-14.619, +4.916] |  |
| learned - reduced | direction precision | -0.201 | [-0.431, +0.040] |  |
| learned - reduced | moving during cue % | +1.515 | [-18.252, +20.737] |  |
| learned - reduced | wrong direction % | +6.297 | [-11.798, +23.755] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.267 | [-0.033, +0.533] |  |
| learned - reduced | RMS jerk | +5.564 | [-2.182, +13.356] |  |
| learned - raw | tracking NRMSE | -0.230 | [-0.355, -0.095] | ✓ |
| learned - raw | correct direction % | -7.584 | [-17.645, +1.805] |  |
| learned - raw | direction precision | +0.019 | [-0.170, +0.223] |  |
| learned - raw | moving during cue % | -32.912 | [-48.807, -17.056] | ✗ |
| learned - raw | wrong direction % | -25.328 | [-42.314, -7.281] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.600 | [-1.033, -0.167] | ✓ |
| learned - raw | RMS jerk | -121.416 | [-133.821, -109.209] | ✓ |
| reduced - raw | tracking NRMSE | -0.201 | [-0.272, -0.130] | ✓ |
| reduced - raw | correct direction % | -2.803 | [-11.791, +6.165] |  |
| reduced - raw | direction precision | +0.108 | [-0.014, +0.235] |  |
| reduced - raw | moving during cue % | -34.428 | [-46.122, -22.650] | ✗ |
| reduced - raw | wrong direction % | -31.625 | [-43.042, -19.472] | ✓ |
| reduced - raw | latency s | +0.217 | [-1.500, +1.889] |  |
| reduced - raw | false starts / trial | -0.867 | [-1.333, -0.400] | ✓ |
| reduced - raw | RMS jerk | -126.980 | [-138.382, -116.082] | ✓ |

One subject (S039), two held-out runs, simulation only.
