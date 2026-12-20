# Fair comparison and trial-level statistics - S020 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.039 | 152.3 | -2.61 | 21.1 | 0.27 | 71.2 | 50.1 | 11.2 | 25.9 | 0.50 |
| Butterworth, Phase 5 params | 0.911 | 0.4 | -2.07 | 21.0 | 0.31 | 53.8 | 32.8 | 10.7 | 10.2 | 0.38 |
| Butterworth, re-tuned on the same sim logs | 0.950 | 1.0 | -2.14 | 21.8 | 0.31 | 59.4 | 37.6 | 14.6 | 13.1 | 0.71 |
| learned, command history only | 1.128 | 9.7 | -2.68 | 20.4 | 0.23 | 88.2 | 67.8 | 22.0 | 32.7 | 0.43 |
| learned, decoder probs only | 1.164 | 6.7 | -2.52 | 19.0 | 0.21 | 91.3 | 72.3 | 10.2 | 13.3 | 1.28 |
| learned, probs + command (deployed) | 0.949 | 7.2 | -2.30 | 10.7 | 0.23 | 47.3 | 36.6 | 17.6 | 11.4 | 0.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.010 | [-0.112, +0.138] |  |
| learned - reduced | correct direction % | -12.448 | [-27.662, +2.073] |  |
| learned - reduced | direction precision | -0.190 | [-0.490, +0.114] |  |
| learned - reduced | moving during cue % | -11.282 | [-22.058, -0.145] | ✗ |
| learned - reduced | wrong direction % | +1.166 | [-14.920, +17.046] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.567 | [+0.167, +0.967] | ✗ |
| learned - reduced | RMS jerk | -9.525 | [-17.811, -0.694] | ✓ |
| learned - raw | tracking NRMSE | -0.126 | [-0.218, -0.037] | ✓ |
| learned - raw | correct direction % | -13.701 | [-26.264, -0.741] | ✗ |
| learned - raw | direction precision | -0.109 | [-0.371, +0.152] |  |
| learned - raw | moving during cue % | -32.988 | [-41.354, -24.752] | ✗ |
| learned - raw | wrong direction % | -19.287 | [-33.996, -4.366] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.400 | [-0.033, +0.900] |  |
| learned - raw | RMS jerk | -119.455 | [-137.560, -102.160] | ✓ |
| reduced - raw | tracking NRMSE | -0.137 | [-0.218, -0.049] | ✓ |
| reduced - raw | correct direction % | -1.252 | [-9.692, +6.297] |  |
| reduced - raw | direction precision | +0.005 | [-0.106, +0.112] |  |
| reduced - raw | moving during cue % | -21.706 | [-31.944, -11.310] | ✗ |
| reduced - raw | wrong direction % | -20.454 | [-30.770, -9.917] | ✓ |
| reduced - raw | latency s | +0.568 | [-0.396, +1.458] |  |
| reduced - raw | false starts / trial | -0.167 | [-0.567, +0.233] |  |
| reduced - raw | RMS jerk | -109.930 | [-128.820, -91.217] | ✓ |

One subject (S020), two held-out runs, simulation only.
