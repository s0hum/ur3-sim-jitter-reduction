# Fair comparison and trial-level statistics - S009 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 126.1 | -3.80 | 6.6 | 0.17 | 35.6 | 29.0 | 18.0 | 19.9 | 1.49 |
| Butterworth, Phase 5 params | 0.869 | 0.4 | -2.32 | 3.7 | 0.13 | 24.3 | 20.6 | 11.7 | 8.7 | 2.57 |
| Butterworth, re-tuned on the same sim logs | 0.880 | 1.0 | -2.31 | 5.4 | 0.17 | 28.3 | 22.9 | 13.7 | 12.1 | 2.09 |
| learned, command history only | 1.187 | 9.9 | -2.62 | 19.5 | 0.22 | 87.2 | 67.7 | 31.7 | 34.7 | 0.72 |
| learned, decoder probs only | 0.736 | 1.1 | -1.57 | 0.0 | 0.00 | 3.0 | 3.0 | 1.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.785 | 2.7 | -2.02 | 0.2 | 0.03 | 9.5 | 9.3 | 2.4 | 1.5 | 3.06 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.094 | [-0.137, -0.052] | ✓ |
| learned - reduced | correct direction % | -2.266 | [-6.009, -0.117] | ✗ |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -17.264 | [-25.587, -9.351] | ✗ |
| learned - reduced | wrong direction % | -14.998 | [-22.929, -7.540] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.533 | [-0.733, -0.333] | ✓ |
| learned - reduced | RMS jerk | -12.639 | [-20.320, -5.335] | ✓ |
| learned - raw | tracking NRMSE | -0.200 | [-0.252, -0.147] | ✓ |
| learned - raw | correct direction % | -6.547 | [-11.739, -2.208] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -32.608 | [-43.753, -21.933] | ✗ |
| learned - raw | wrong direction % | -26.061 | [-36.132, -16.744] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -1.167 | [-1.567, -0.800] | ✓ |
| learned - raw | RMS jerk | -104.710 | [-120.378, -88.957] | ✓ |
| reduced - raw | tracking NRMSE | -0.107 | [-0.152, -0.061] | ✓ |
| reduced - raw | correct direction % | -4.281 | [-8.021, -1.223] | ✗ |
| reduced - raw | direction precision | +0.029 | [-0.183, +0.249] |  |
| reduced - raw | moving during cue % | -15.344 | [-23.995, -6.734] | ✗ |
| reduced - raw | wrong direction % | -11.062 | [-18.870, -3.212] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.633 | [-1.000, -0.267] | ✓ |
| reduced - raw | RMS jerk | -92.072 | [-107.142, -76.358] | ✓ |

One subject (S009), two held-out runs, simulation only.
