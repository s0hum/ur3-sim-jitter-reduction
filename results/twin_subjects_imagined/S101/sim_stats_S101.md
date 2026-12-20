# Fair comparison and trial-level statistics - S101 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 169.5 | -2.71 | 19.5 | 0.28 | 70.3 | 50.8 | 12.6 | 31.5 | 1.12 |
| Butterworth, Phase 5 params | 0.980 | 2.2 | -2.88 | 15.6 | 0.29 | 55.4 | 39.7 | 24.3 | 20.0 | 0.92 |
| Butterworth, re-tuned on the same sim logs | 0.995 | 1.0 | -2.87 | 16.4 | 0.28 | 57.9 | 41.5 | 20.1 | 16.9 | 0.65 |
| learned, command history only | 1.012 | 0.5 | -2.42 | 12.5 | 0.21 | 58.7 | 46.3 | 14.9 | 12.4 | 0.60 |
| learned, decoder probs only | 0.991 | 0.5 | -2.39 | 15.8 | 0.28 | 62.5 | 46.7 | 17.3 | 9.3 | 1.42 |
| learned, probs + command (deployed) | 1.017 | 0.5 | -2.40 | 14.9 | 0.24 | 64.6 | 49.7 | 15.4 | 11.9 | 0.58 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.139 | [-0.260, -0.001] | ✓ |
| learned - reduced | correct direction % | -9.493 | [-19.576, -1.183] | ✗ |
| learned - reduced | direction precision | -0.238 | [-0.523, +0.048] |  |
| learned - reduced | moving during cue % | -18.846 | [-33.866, -3.647] | ✗ |
| learned - reduced | wrong direction % | -9.353 | [-25.571, +7.216] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.467, +0.267] |  |
| learned - reduced | RMS jerk | -11.255 | [-18.894, -4.027] | ✓ |
| learned - raw | tracking NRMSE | -0.222 | [-0.318, -0.120] | ✓ |
| learned - raw | correct direction % | -18.199 | [-29.045, -8.389] | ✗ |
| learned - raw | direction precision | -0.230 | [-0.454, -0.002] | ✗ |
| learned - raw | moving during cue % | -46.428 | [-59.542, -32.364] | ✗ |
| learned - raw | wrong direction % | -28.229 | [-42.846, -12.541] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.300 | [-0.633, +0.067] |  |
| learned - raw | RMS jerk | -138.707 | [-156.548, -119.928] | ✓ |
| reduced - raw | tracking NRMSE | -0.083 | [-0.158, -0.015] | ✓ |
| reduced - raw | correct direction % | -8.706 | [-16.109, -2.068] | ✗ |
| reduced - raw | direction precision | -0.009 | [-0.088, +0.064] |  |
| reduced - raw | moving during cue % | -27.582 | [-40.318, -14.035] | ✗ |
| reduced - raw | wrong direction % | -18.876 | [-31.567, -6.029] | ✓ |
| reduced - raw | latency s | +0.542 | [-0.870, +1.797] |  |
| reduced - raw | false starts / trial | -0.200 | [-0.633, +0.233] |  |
| reduced - raw | RMS jerk | -127.452 | [-144.942, -108.928] | ✓ |

One subject (S101), two held-out runs, simulation only.
