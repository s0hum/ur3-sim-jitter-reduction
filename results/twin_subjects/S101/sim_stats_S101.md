# Fair comparison and trial-level statistics - S101 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.009 | 159.8 | -3.03 | 10.5 | 0.22 | 59.2 | 48.7 | 12.1 | 32.9 | 0.88 |
| Butterworth, Phase 5 params | 0.935 | 2.1 | -2.31 | 8.5 | 0.21 | 46.7 | 38.2 | 15.4 | 19.8 | 0.66 |
| Butterworth, re-tuned on the same sim logs | 0.955 | 3.6 | -2.47 | 9.0 | 0.21 | 50.6 | 41.5 | 18.7 | 26.0 | 1.17 |
| learned, command history only | 1.035 | 9.9 | -2.54 | 11.9 | 0.22 | 62.2 | 50.3 | 20.1 | 34.8 | 1.56 |
| learned, decoder probs only | 0.704 | 2.3 | -1.56 | 0.4 | 0.27 | 1.3 | 0.9 | 0.9 | 1.2 | 1.12 |
| learned, probs + command (deployed) | 0.739 | 2.7 | -1.71 | 0.2 | 0.02 | 6.9 | 6.8 | 3.7 | 2.4 | 1.70 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.215 | [-0.276, -0.151] | ✓ |
| learned - reduced | correct direction % | -7.801 | [-12.696, -3.752] | ✗ |
| learned - reduced | direction precision | -0.310 | [-0.643, -0.020] | ✗ |
| learned - reduced | moving during cue % | -40.339 | [-51.093, -29.473] | ✗ |
| learned - reduced | wrong direction % | -32.538 | [-42.540, -22.137] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.900 | [-1.200, -0.600] | ✓ |
| learned - reduced | RMS jerk | -21.504 | [-28.892, -13.997] | ✓ |
| learned - raw | tracking NRMSE | -0.270 | [-0.334, -0.204] | ✓ |
| learned - raw | correct direction % | -10.530 | [-15.807, -5.971] | ✗ |
| learned - raw | direction precision | -0.336 | [-0.597, -0.116] | ✗ |
| learned - raw | moving during cue % | -53.960 | [-65.569, -41.962] | ✗ |
| learned - raw | wrong direction % | -43.430 | [-55.467, -31.175] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.733 | [-1.000, -0.467] | ✓ |
| learned - raw | RMS jerk | -138.697 | [-156.219, -120.166] | ✓ |
| reduced - raw | tracking NRMSE | -0.055 | [-0.086, -0.026] | ✓ |
| reduced - raw | correct direction % | -2.729 | [-5.645, +0.146] |  |
| reduced - raw | direction precision | +0.010 | [-0.046, +0.063] |  |
| reduced - raw | moving during cue % | -13.622 | [-18.517, -8.449] | ✗ |
| reduced - raw | wrong direction % | -10.892 | [-16.263, -5.537] | ✓ |
| reduced - raw | latency s | +0.715 | [+0.473, +0.958] | ✗ |
| reduced - raw | false starts / trial | +0.167 | [-0.100, +0.433] |  |
| reduced - raw | RMS jerk | -117.193 | [-134.230, -99.320] | ✓ |

One subject (S101), two held-out runs, simulation only.
