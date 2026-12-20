# Fair comparison and trial-level statistics - S003 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.031 | 143.8 | -2.69 | 31.4 | 0.38 | 74.8 | 43.4 | 7.9 | 25.3 | 0.80 |
| Butterworth, Phase 5 params | 0.999 | 3.2 | -2.54 | 28.3 | 0.38 | 68.3 | 40.0 | 19.1 | 20.3 | 0.86 |
| Butterworth, re-tuned on the same sim logs | 0.991 | 1.0 | -2.50 | 26.3 | 0.37 | 66.4 | 40.1 | 17.7 | 16.9 | 1.38 |
| learned, command history only | 1.051 | 9.2 | -2.68 | 29.6 | 0.35 | 77.7 | 48.1 | 27.5 | 22.4 | 1.61 |
| learned, decoder probs only | 1.188 | 7.5 | -2.57 | 30.6 | 0.31 | 97.3 | 66.8 | 18.2 | 15.3 | 0.98 |
| learned, probs + command (deployed) | 0.974 | 7.1 | -2.80 | 17.4 | 0.29 | 53.1 | 35.7 | 15.4 | 10.3 | 2.47 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.033 | [-0.104, +0.042] |  |
| learned - reduced | correct direction % | -1.721 | [-11.584, +6.967] |  |
| learned - reduced | direction precision | -0.063 | [-0.153, +0.027] |  |
| learned - reduced | moving during cue % | -3.934 | [-20.382, +12.829] |  |
| learned - reduced | wrong direction % | -2.212 | [-15.223, +10.467] |  |
| learned - reduced | latency s | -0.344 | [-1.049, +0.427] |  |
| learned - reduced | false starts / trial | +0.267 | [-0.167, +0.700] |  |
| learned - reduced | RMS jerk | -1.312 | [-9.839, +7.395] |  |
| learned - raw | tracking NRMSE | -0.053 | [-0.129, +0.030] |  |
| learned - raw | correct direction % | -13.619 | [-24.083, -3.882] | ✗ |
| learned - raw | direction precision | -0.062 | [-0.172, +0.040] |  |
| learned - raw | moving during cue % | -21.099 | [-34.599, -6.633] | ✗ |
| learned - raw | wrong direction % | -7.480 | [-18.432, +3.691] |  |
| learned - raw | latency s | +0.424 | [-0.321, +1.023] |  |
| learned - raw | false starts / trial | +0.400 | [+0.000, +0.833] |  |
| learned - raw | RMS jerk | -106.537 | [-122.063, -90.916] | ✓ |
| reduced - raw | tracking NRMSE | -0.020 | [-0.082, +0.043] |  |
| reduced - raw | correct direction % | -11.898 | [-19.411, -4.638] | ✗ |
| reduced - raw | direction precision | -0.050 | [-0.180, +0.075] |  |
| reduced - raw | moving during cue % | -17.165 | [-24.723, -9.700] | ✗ |
| reduced - raw | wrong direction % | -5.267 | [-14.881, +4.286] |  |
| reduced - raw | latency s | +0.957 | [+0.136, +1.594] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.233, +0.500] |  |
| reduced - raw | RMS jerk | -105.225 | [-118.865, -91.579] | ✓ |

One subject (S003), two held-out runs, simulation only.
