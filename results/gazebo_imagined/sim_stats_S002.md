# Fair comparison and trial-level statistics - S002 (gazebo)

5 training and 6 test sessions (gazebo). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 0.993).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same gazebo training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 115.6 | -2.65 | 20.5 | 0.41 | 55.2 | 34.8 | 11.2 | 16.2 | 1.88 |
| Butterworth, Phase 5 params | 0.915 | 1.5 | -2.31 | 19.2 | 0.41 | 52.0 | 32.8 | 13.2 | 12.8 | 2.07 |
| Butterworth, re-tuned on the same sim logs | 0.880 | 0.4 | -2.14 | 17.0 | 0.40 | 47.7 | 30.7 | 11.2 | 9.9 | 2.08 |
| learned, command history only | 0.712 | 0.1 | -1.72 | 1.8 | 0.50 | 4.3 | 2.5 | 2.4 | 1.0 | 0.10 |
| learned, decoder probs only | 0.714 | 0.1 | -1.68 | 2.7 | 0.38 | 7.0 | 4.3 | 1.0 | 1.2 | 1.44 |
| learned, probs + command (deployed) | 1.041 | 0.4 | -2.38 | 24.2 | 0.31 | 75.9 | 51.6 | 13.2 | 13.8 | 0.97 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.044 | [-0.151, +0.058] |  |
| learned - reduced | correct direction % | -0.306 | [-12.729, +13.146] |  |
| learned - reduced | direction precision | -0.019 | [-0.237, +0.208] |  |
| learned - reduced | moving during cue % | -0.953 | [-14.240, +13.248] |  |
| learned - reduced | wrong direction % | -0.647 | [-15.053, +13.739] |  |
| learned - reduced | latency s | +0.492 | [-1.104, +1.856] |  |
| learned - reduced | false starts / trial | +0.300 | [-0.033, +0.633] |  |
| learned - reduced | RMS jerk | -1.964 | [-15.405, +11.499] |  |
| learned - raw | tracking NRMSE | -0.072 | [-0.172, +0.019] |  |
| learned - raw | correct direction % | -2.499 | [-14.557, +9.981] |  |
| learned - raw | direction precision | -0.052 | [-0.245, +0.145] |  |
| learned - raw | moving during cue % | -5.124 | [-18.095, +7.846] |  |
| learned - raw | wrong direction % | -2.626 | [-16.209, +10.652] |  |
| learned - raw | latency s | +1.226 | [+0.163, +2.331] | ✗ |
| learned - raw | false starts / trial | +0.100 | [-0.200, +0.433] |  |
| learned - raw | RMS jerk | -114.625 | [-132.799, -96.553] | ✓ |
| reduced - raw | tracking NRMSE | -0.028 | [-0.080, +0.028] |  |
| reduced - raw | correct direction % | -2.193 | [-9.483, +5.534] |  |
| reduced - raw | direction precision | -0.019 | [-0.086, +0.043] |  |
| reduced - raw | moving during cue % | -4.172 | [-14.866, +6.245] |  |
| reduced - raw | wrong direction % | -1.979 | [-9.098, +5.192] |  |
| reduced - raw | latency s | +0.833 | [+0.427, +1.217] | ✗ |
| reduced - raw | false starts / trial | -0.200 | [-0.533, +0.133] |  |
| reduced - raw | RMS jerk | -112.660 | [-134.319, -90.783] | ✓ |

One subject (S002), two held-out runs, simulation only.
