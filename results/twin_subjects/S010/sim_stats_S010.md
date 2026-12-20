# Fair comparison and trial-level statistics - S010 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 122.4 | -2.78 | 38.0 | 0.45 | 81.6 | 43.6 | 11.2 | 20.8 | 1.11 |
| Butterworth, Phase 5 params | 0.965 | 2.7 | -2.57 | 35.9 | 0.44 | 78.5 | 42.6 | 19.0 | 19.4 | 1.38 |
| Butterworth, re-tuned on the same sim logs | 0.949 | 1.0 | -2.27 | 32.7 | 0.42 | 74.7 | 42.0 | 14.6 | 16.2 | 1.71 |
| learned, command history only | 0.916 | 1.3 | -2.59 | 26.5 | 0.43 | 59.5 | 33.0 | 12.2 | 11.9 | 1.68 |
| learned, decoder probs only | 0.954 | 1.1 | -2.37 | 30.3 | 0.39 | 74.2 | 44.0 | 14.1 | 9.7 | 1.06 |
| learned, probs + command (deployed) | 1.009 | 1.3 | -2.24 | 27.0 | 0.34 | 77.3 | 50.2 | 11.2 | 7.3 | 0.85 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.173 | [-0.264, -0.084] | ✓ |
| learned - reduced | correct direction % | -18.383 | [-28.986, -8.060] | ✗ |
| learned - reduced | direction precision | -0.012 | [-0.185, +0.183] |  |
| learned - reduced | moving during cue % | -47.984 | [-59.374, -36.214] | ✗ |
| learned - reduced | wrong direction % | -29.601 | [-41.534, -18.186] | ✓ |
| learned - reduced | latency s | +0.242 | [+0.022, +0.550] | ✗ |
| learned - reduced | false starts / trial | -0.500 | [-0.900, -0.133] | ✓ |
| learned - reduced | RMS jerk | -9.760 | [-18.808, -0.429] | ✓ |
| learned - raw | tracking NRMSE | -0.209 | [-0.307, -0.110] | ✓ |
| learned - raw | correct direction % | -22.205 | [-33.375, -11.482] | ✗ |
| learned - raw | direction precision | -0.040 | [-0.224, +0.163] |  |
| learned - raw | moving during cue % | -55.705 | [-68.015, -43.207] | ✗ |
| learned - raw | wrong direction % | -33.500 | [-46.056, -21.265] | ✓ |
| learned - raw | latency s | +0.422 | [+0.120, +0.823] | ✗ |
| learned - raw | false starts / trial | -0.100 | [-0.467, +0.300] |  |
| learned - raw | RMS jerk | -92.008 | [-105.161, -77.854] | ✓ |
| reduced - raw | tracking NRMSE | -0.036 | [-0.060, -0.013] | ✓ |
| reduced - raw | correct direction % | -3.821 | [-6.093, -1.771] | ✗ |
| reduced - raw | direction precision | -0.012 | [-0.038, +0.016] |  |
| reduced - raw | moving during cue % | -7.721 | [-11.001, -4.369] | ✗ |
| reduced - raw | wrong direction % | -3.899 | [-6.480, -1.516] | ✓ |
| reduced - raw | latency s | +0.333 | [+0.211, +0.479] | ✗ |
| reduced - raw | false starts / trial | +0.400 | [+0.067, +0.733] | ✗ |
| reduced - raw | RMS jerk | -82.247 | [-96.069, -67.668] | ✓ |

One subject (S010), two held-out runs, simulation only.
