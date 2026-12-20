# Fair comparison and trial-level statistics - S104 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 147.4 | -2.54 | 24.5 | 0.42 | 66.2 | 41.7 | 10.2 | 29.8 | 1.38 |
| Butterworth, Phase 5 params | 0.929 | 1.9 | -2.39 | 20.6 | 0.41 | 56.9 | 36.3 | 17.1 | 20.8 | 1.42 |
| Butterworth, re-tuned on the same sim logs | 0.944 | 1.0 | -2.21 | 20.0 | 0.39 | 57.4 | 37.4 | 15.6 | 18.7 | 1.66 |
| learned, command history only | 1.116 | 9.8 | -2.71 | 26.3 | 0.29 | 90.3 | 64.0 | 19.5 | 38.5 | 0.85 |
| learned, decoder probs only | 0.796 | 4.1 | -1.92 | 6.4 | 0.24 | 26.3 | 19.9 | 4.4 | 5.1 | 1.97 |
| learned, probs + command (deployed) | 1.085 | 8.2 | -2.59 | 31.1 | 0.32 | 93.7 | 62.6 | 14.1 | 27.1 | 0.67 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.155 | [+0.090, +0.222] | ✗ |
| learned - reduced | correct direction % | +2.985 | [-5.540, +11.851] |  |
| learned - reduced | direction precision | -0.080 | [-0.207, +0.048] |  |
| learned - reduced | moving during cue % | +27.884 | [+15.650, +40.006] | ✓ |
| learned - reduced | wrong direction % | +24.899 | [+13.759, +36.032] | ✗ |
| learned - reduced | latency s | -0.650 | [-1.480, -0.003] | ✓ |
| learned - reduced | false starts / trial | +0.300 | [-0.133, +0.767] |  |
| learned - reduced | RMS jerk | +2.871 | [-7.136, +12.828] |  |
| learned - raw | tracking NRMSE | +0.090 | [+0.026, +0.159] | ✗ |
| learned - raw | correct direction % | -0.231 | [-9.416, +9.225] |  |
| learned - raw | direction precision | -0.079 | [-0.184, +0.044] |  |
| learned - raw | moving during cue % | +17.244 | [+4.747, +29.958] | ✓ |
| learned - raw | wrong direction % | +17.474 | [+5.972, +29.384] | ✗ |
| learned - raw | latency s | -0.387 | [-1.132, +0.197] |  |
| learned - raw | false starts / trial | +0.833 | [+0.433, +1.267] | ✗ |
| learned - raw | RMS jerk | -94.454 | [-114.239, -73.339] | ✓ |
| reduced - raw | tracking NRMSE | -0.066 | [-0.101, -0.031] | ✓ |
| reduced - raw | correct direction % | -3.215 | [-6.341, -0.266] | ✗ |
| reduced - raw | direction precision | +0.018 | [-0.051, +0.092] |  |
| reduced - raw | moving during cue % | -10.640 | [-14.934, -6.201] | ✗ |
| reduced - raw | wrong direction % | -7.424 | [-11.952, -3.196] | ✓ |
| reduced - raw | latency s | +0.274 | [+0.140, +0.404] | ✗ |
| reduced - raw | false starts / trial | +0.533 | [+0.267, +0.833] | ✗ |
| reduced - raw | RMS jerk | -97.324 | [-116.801, -77.597] | ✓ |

One subject (S104), two held-out runs, simulation only.
