# Fair comparison and trial-level statistics - S108 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.930 | 126.7 | -2.85 | 20.7 | 0.37 | 53.7 | 33.0 | 10.2 | 21.1 | 1.75 |
| Butterworth, Phase 5 params | 0.840 | 0.4 | -2.03 | 18.4 | 0.37 | 43.0 | 24.6 | 10.2 | 8.7 | 1.62 |
| Butterworth, re-tuned on the same sim logs | 0.841 | 0.4 | -2.05 | 18.5 | 0.37 | 43.1 | 24.6 | 9.8 | 8.7 | 1.69 |
| learned, command history only | 0.841 | 0.6 | -2.03 | 15.0 | 0.32 | 33.9 | 18.9 | 7.3 | 7.3 | 2.13 |
| learned, decoder probs only | 0.852 | 0.6 | -1.99 | 10.2 | 0.29 | 35.8 | 25.5 | 7.8 | 5.3 | 2.08 |
| learned, probs + command (deployed) | 0.885 | 0.7 | -2.14 | 17.4 | 0.33 | 46.1 | 28.7 | 9.8 | 7.3 | 1.97 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.013 | [-0.056, +0.030] |  |
| learned - reduced | correct direction % | -2.550 | [-7.811, +2.670] |  |
| learned - reduced | direction precision | +0.052 | [-0.071, +0.198] |  |
| learned - reduced | moving during cue % | -4.305 | [-11.750, +3.384] |  |
| learned - reduced | wrong direction % | -1.754 | [-8.031, +5.404] |  |
| learned - reduced | latency s | +0.091 | [-0.131, +0.324] |  |
| learned - reduced | false starts / trial | +0.100 | [-0.100, +0.333] |  |
| learned - reduced | RMS jerk | -0.826 | [-7.422, +5.856] |  |
| learned - raw | tracking NRMSE | -0.103 | [-0.166, -0.044] | ✓ |
| learned - raw | correct direction % | -7.104 | [-14.808, +0.916] |  |
| learned - raw | direction precision | +0.038 | [-0.130, +0.216] |  |
| learned - raw | moving during cue % | -21.864 | [-30.525, -13.124] | ✗ |
| learned - raw | wrong direction % | -14.760 | [-24.704, -4.635] | ✓ |
| learned - raw | latency s | +1.060 | [+0.482, +1.610] | ✗ |
| learned - raw | false starts / trial | -0.167 | [-0.600, +0.267] |  |
| learned - raw | RMS jerk | -93.485 | [-110.033, -75.992] | ✓ |
| reduced - raw | tracking NRMSE | -0.090 | [-0.156, -0.022] | ✓ |
| reduced - raw | correct direction % | -4.553 | [-11.659, +3.004] |  |
| reduced - raw | direction precision | -0.031 | [-0.132, +0.075] |  |
| reduced - raw | moving during cue % | -17.559 | [-25.816, -9.000] | ✗ |
| reduced - raw | wrong direction % | -13.006 | [-20.476, -5.819] | ✓ |
| reduced - raw | latency s | +0.998 | [+0.562, +1.431] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.633, +0.100] |  |
| reduced - raw | RMS jerk | -92.658 | [-109.622, -75.293] | ✓ |

One subject (S108), two held-out runs, simulation only.
