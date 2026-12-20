# Fair comparison and trial-level statistics - S106 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.001 | 157.1 | -3.12 | 20.1 | 0.30 | 61.3 | 41.2 | 14.5 | 30.8 | 0.32 |
| Butterworth, Phase 5 params | 0.929 | 2.0 | -3.26 | 16.9 | 0.31 | 50.3 | 33.4 | 16.3 | 16.9 | 1.00 |
| Butterworth, re-tuned on the same sim logs | 0.910 | 1.2 | -2.66 | 15.9 | 0.31 | 47.8 | 32.0 | 15.9 | 15.5 | 0.94 |
| learned, command history only | 0.699 | 0.3 | -1.48 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.699 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.701 | 0.7 | -1.52 | 0.0 | 0.00 | 0.5 | 0.5 | 0.0 | 0.0 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.210 | [-0.279, -0.143] | ✓ |
| learned - reduced | correct direction % | -16.842 | [-24.237, -10.108] | ✗ |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -50.312 | [-60.250, -40.317] | ✗ |
| learned - reduced | wrong direction % | -33.469 | [-43.317, -24.146] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -1.167 | [-1.533, -0.833] | ✓ |
| learned - reduced | RMS jerk | -16.961 | [-24.350, -10.062] | ✓ |
| learned - raw | tracking NRMSE | -0.281 | [-0.347, -0.213] | ✓ |
| learned - raw | correct direction % | -20.072 | [-28.722, -12.020] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -61.057 | [-72.032, -49.754] | ✗ |
| learned - raw | wrong direction % | -40.985 | [-51.137, -31.099] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.933 | [-1.233, -0.633] | ✓ |
| learned - raw | RMS jerk | -135.819 | [-153.478, -116.694] | ✓ |
| reduced - raw | tracking NRMSE | -0.070 | [-0.086, -0.055] | ✓ |
| reduced - raw | correct direction % | -3.230 | [-5.854, -0.742] | ✗ |
| reduced - raw | direction precision | +0.023 | [-0.011, +0.061] |  |
| reduced - raw | moving during cue % | -10.746 | [-14.243, -7.246] | ✗ |
| reduced - raw | wrong direction % | -7.516 | [-9.827, -5.317] | ✓ |
| reduced - raw | latency s | +0.593 | [+0.276, +0.980] | ✗ |
| reduced - raw | false starts / trial | +0.233 | [-0.067, +0.533] |  |
| reduced - raw | RMS jerk | -118.858 | [-137.433, -100.197] | ✓ |

One subject (S106), two held-out runs, simulation only.
