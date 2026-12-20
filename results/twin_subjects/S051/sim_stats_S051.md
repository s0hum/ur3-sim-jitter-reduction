# Fair comparison and trial-level statistics - S051 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.017 | 166.0 | -3.12 | 15.5 | 0.28 | 62.4 | 46.9 | 7.3 | 37.8 | 2.06 |
| Butterworth, Phase 5 params | 0.937 | 2.2 | -2.28 | 11.8 | 0.28 | 46.2 | 34.3 | 14.6 | 20.4 | 2.34 |
| Butterworth, re-tuned on the same sim logs | 0.936 | 2.2 | -2.26 | 11.6 | 0.28 | 45.4 | 33.8 | 14.6 | 20.4 | 2.42 |
| learned, command history only | 0.852 | 0.4 | -1.93 | 5.5 | 0.27 | 27.3 | 21.8 | 10.7 | 9.2 | 2.95 |
| learned, decoder probs only | 0.935 | 0.4 | -1.86 | 22.0 | 0.32 | 69.6 | 47.6 | 6.3 | 10.9 | 1.58 |
| learned, probs + command (deployed) | 0.910 | 0.4 | -1.92 | 20.3 | 0.38 | 56.1 | 35.7 | 7.3 | 13.1 | 1.93 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.070 | [-0.168, +0.023] |  |
| learned - reduced | correct direction % | +2.227 | [-5.830, +10.462] |  |
| learned - reduced | direction precision | +0.018 | [-0.223, +0.269] |  |
| learned - reduced | moving during cue % | -7.281 | [-15.555, +1.276] |  |
| learned - reduced | wrong direction % | -9.509 | [-18.690, -0.628] | ✓ |
| learned - reduced | latency s | +0.833 | [+0.160, +1.760] | ✗ |
| learned - reduced | false starts / trial | -0.033 | [-0.333, +0.267] |  |
| learned - reduced | RMS jerk | -2.393 | [-12.429, +8.018] |  |
| learned - raw | tracking NRMSE | -0.157 | [-0.256, -0.064] | ✓ |
| learned - raw | correct direction % | -5.422 | [-14.403, +3.489] |  |
| learned - raw | direction precision | +0.057 | [-0.141, +0.256] |  |
| learned - raw | moving during cue % | -29.074 | [-39.518, -18.173] | ✗ |
| learned - raw | wrong direction % | -23.652 | [-34.805, -13.002] | ✓ |
| learned - raw | latency s | +0.786 | [+0.120, +1.574] | ✗ |
| learned - raw | false starts / trial | +0.100 | [-0.233, +0.400] |  |
| learned - raw | RMS jerk | -132.026 | [-151.463, -112.997] | ✓ |
| reduced - raw | tracking NRMSE | -0.087 | [-0.114, -0.060] | ✓ |
| reduced - raw | correct direction % | -7.649 | [-11.811, -3.737] | ✗ |
| reduced - raw | direction precision | -0.030 | [-0.099, +0.041] |  |
| reduced - raw | moving during cue % | -21.793 | [-28.933, -14.508] | ✗ |
| reduced - raw | wrong direction % | -14.144 | [-19.463, -8.806] | ✓ |
| reduced - raw | latency s | +0.838 | [+0.673, +1.009] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.200, +0.467] |  |
| reduced - raw | RMS jerk | -129.633 | [-149.629, -109.719] | ✓ |

One subject (S051), two held-out runs, simulation only.
