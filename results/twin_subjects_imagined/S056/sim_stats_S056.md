# Fair comparison and trial-level statistics - S056 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 137.8 | -2.61 | 21.6 | 0.30 | 60.2 | 38.5 | 12.2 | 22.5 | 0.74 |
| Butterworth, Phase 5 params | 0.952 | 1.8 | -2.36 | 19.1 | 0.30 | 52.6 | 33.5 | 16.1 | 14.1 | 0.90 |
| Butterworth, re-tuned on the same sim logs | 0.937 | 1.1 | -2.33 | 18.2 | 0.30 | 50.4 | 32.3 | 14.6 | 12.6 | 1.42 |
| learned, command history only | 0.901 | 0.4 | -2.28 | 16.7 | 0.33 | 41.5 | 24.8 | 8.3 | 7.5 | 1.90 |
| learned, decoder probs only | 0.997 | 0.3 | -2.58 | 16.4 | 0.25 | 54.2 | 37.8 | 9.3 | 7.8 | 1.26 |
| learned, probs + command (deployed) | 0.993 | 0.3 | -2.17 | 19.8 | 0.29 | 58.8 | 39.0 | 9.8 | 6.5 | 1.54 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.081 | [-0.194, +0.029] |  |
| learned - reduced | correct direction % | +2.522 | [-5.140, +10.564] |  |
| learned - reduced | direction precision | +0.031 | [-0.098, +0.161] |  |
| learned - reduced | moving during cue % | +0.937 | [-12.737, +14.774] |  |
| learned - reduced | wrong direction % | -1.585 | [-14.009, +10.858] |  |
| learned - reduced | latency s | +0.100 | [-0.298, +0.722] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.133, +0.400] |  |
| learned - reduced | RMS jerk | -1.219 | [-10.160, +8.187] |  |
| learned - raw | tracking NRMSE | -0.146 | [-0.274, -0.030] | ✓ |
| learned - raw | correct direction % | -2.773 | [-13.097, +7.673] |  |
| learned - raw | direction precision | +0.050 | [-0.111, +0.218] |  |
| learned - raw | moving during cue % | -17.611 | [-31.902, -2.896] | ✗ |
| learned - raw | wrong direction % | -14.838 | [-28.707, -0.618] | ✓ |
| learned - raw | latency s | +0.726 | [+0.320, +1.186] | ✗ |
| learned - raw | false starts / trial | -0.033 | [-0.333, +0.267] |  |
| learned - raw | RMS jerk | -89.901 | [-108.845, -69.438] | ✓ |
| reduced - raw | tracking NRMSE | -0.065 | [-0.131, -0.003] | ✓ |
| reduced - raw | correct direction % | -5.295 | [-11.901, +1.125] |  |
| reduced - raw | direction precision | +0.018 | [-0.056, +0.094] |  |
| reduced - raw | moving during cue % | -18.549 | [-27.257, -10.098] | ✗ |
| reduced - raw | wrong direction % | -13.253 | [-22.400, -4.884] | ✓ |
| reduced - raw | latency s | +0.929 | [+0.549, +1.298] | ✗ |
| reduced - raw | false starts / trial | -0.167 | [-0.533, +0.233] |  |
| reduced - raw | RMS jerk | -88.682 | [-107.638, -68.321] | ✓ |

One subject (S056), two held-out runs, simulation only.
