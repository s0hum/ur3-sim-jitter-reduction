# Fair comparison and trial-level statistics - S097 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.994 | 152.1 | -3.87 | 17.3 | 0.27 | 56.6 | 39.3 | 20.0 | 32.2 | 2.31 |
| Butterworth, Phase 5 params | 0.951 | 0.9 | -2.60 | 14.8 | 0.23 | 53.4 | 38.7 | 15.6 | 15.0 | 1.96 |
| Butterworth, re-tuned on the same sim logs | 0.920 | 0.4 | -2.32 | 13.9 | 0.23 | 50.0 | 36.1 | 10.7 | 10.4 | 0.33 |
| learned, command history only | 1.174 | 9.0 | -2.66 | 25.0 | 0.29 | 86.4 | 61.3 | 27.3 | 33.7 | 0.92 |
| learned, decoder probs only | 1.187 | 8.6 | -2.60 | 20.6 | 0.24 | 87.1 | 66.4 | 21.5 | 29.3 | 1.18 |
| learned, probs + command (deployed) | 0.841 | 5.5 | -2.10 | 4.9 | 0.21 | 19.3 | 14.4 | 14.1 | 8.0 | 2.88 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.033 | [-0.112, +0.044] |  |
| learned - reduced | correct direction % | -10.582 | [-19.635, -2.733] | ✗ |
| learned - reduced | direction precision | -0.058 | [-0.351, +0.250] |  |
| learned - reduced | moving during cue % | -24.222 | [-38.990, -9.889] | ✗ |
| learned - reduced | wrong direction % | -13.640 | [-27.760, -0.471] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.667 | [+0.233, +1.133] | ✗ |
| learned - reduced | RMS jerk | -2.402 | [-10.201, +5.297] |  |
| learned - raw | tracking NRMSE | -0.161 | [-0.219, -0.097] | ✓ |
| learned - raw | correct direction % | -16.195 | [-24.717, -8.280] | ✗ |
| learned - raw | direction precision | -0.185 | [-0.408, +0.042] |  |
| learned - raw | moving during cue % | -41.552 | [-52.415, -29.724] | ✗ |
| learned - raw | wrong direction % | -25.357 | [-36.284, -13.494] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.400 | [-0.833, +0.067] |  |
| learned - raw | RMS jerk | -127.036 | [-142.226, -112.043] | ✓ |
| reduced - raw | tracking NRMSE | -0.128 | [-0.209, -0.042] | ✓ |
| reduced - raw | correct direction % | -5.613 | [-15.366, +4.185] |  |
| reduced - raw | direction precision | +0.121 | [-0.035, +0.288] |  |
| reduced - raw | moving during cue % | -17.330 | [-30.986, -3.695] | ✗ |
| reduced - raw | wrong direction % | -11.717 | [-23.717, +0.585] |  |
| reduced - raw | latency s | +0.089 | [-1.554, +1.582] |  |
| reduced - raw | false starts / trial | -1.067 | [-1.433, -0.700] | ✓ |
| reduced - raw | RMS jerk | -124.633 | [-143.247, -106.650] | ✓ |

One subject (S097), two held-out runs, simulation only.
