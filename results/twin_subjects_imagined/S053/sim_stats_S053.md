# Fair comparison and trial-level statistics - S053 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 149.9 | -3.02 | 11.6 | 0.18 | 66.7 | 55.1 | 8.3 | 30.5 | 1.56 |
| Butterworth, Phase 5 params | 0.997 | 1.1 | -2.40 | 9.5 | 0.16 | 59.8 | 50.3 | 16.1 | 17.0 | 1.98 |
| Butterworth, re-tuned on the same sim logs | 1.002 | 1.1 | -2.40 | 9.1 | 0.15 | 60.3 | 51.2 | 15.6 | 17.0 | 1.66 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.743 | 2.6 | -1.56 | 0.2 | 0.18 | 5.3 | 5.1 | 2.9 | 1.0 | 1.38 |
| learned, probs + command (deployed) | 0.796 | 3.7 | -2.20 | 0.5 | 0.13 | 14.1 | 13.6 | 6.8 | 2.2 | 1.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.224 | [-0.301, -0.147] | ✓ |
| learned - reduced | correct direction % | -7.318 | [-12.621, -2.513] | ✗ |
| learned - reduced | direction precision | -0.078 | [-0.426, +0.321] |  |
| learned - reduced | moving during cue % | -45.803 | [-60.050, -30.593] | ✗ |
| learned - reduced | wrong direction % | -38.485 | [-52.158, -24.304] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.500 | [-0.733, -0.267] | ✓ |
| learned - reduced | RMS jerk | -15.643 | [-24.373, -6.376] | ✓ |
| learned - raw | tracking NRMSE | -0.274 | [-0.348, -0.199] | ✓ |
| learned - raw | correct direction % | -10.844 | [-17.767, -4.678] | ✗ |
| learned - raw | direction precision | -0.092 | [-0.395, +0.240] |  |
| learned - raw | moving during cue % | -56.553 | [-70.580, -41.499] | ✗ |
| learned - raw | wrong direction % | -45.710 | [-60.318, -31.183] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.300 | [-0.600, -0.033] | ✓ |
| learned - raw | RMS jerk | -126.622 | [-142.470, -110.090] | ✓ |
| reduced - raw | tracking NRMSE | -0.050 | [-0.089, -0.010] | ✓ |
| reduced - raw | correct direction % | -3.526 | [-7.279, -0.051] | ✗ |
| reduced - raw | direction precision | -0.022 | [-0.068, +0.025] |  |
| reduced - raw | moving during cue % | -10.750 | [-18.356, -3.176] | ✗ |
| reduced - raw | wrong direction % | -7.224 | [-15.338, +0.701] |  |
| reduced - raw | latency s | +0.085 | [-1.490, +1.288] |  |
| reduced - raw | false starts / trial | +0.200 | [-0.067, +0.467] |  |
| reduced - raw | RMS jerk | -110.979 | [-128.981, -92.625] | ✓ |

One subject (S053), two held-out runs, simulation only.
