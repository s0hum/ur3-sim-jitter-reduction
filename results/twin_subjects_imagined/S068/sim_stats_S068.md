# Fair comparison and trial-level statistics - S068 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.897 | 132.0 | -2.84 | 15.3 | 0.38 | 41.0 | 25.7 | 6.8 | 23.5 | 0.86 |
| Butterworth, Phase 5 params | 0.835 | 1.7 | -2.14 | 12.1 | 0.37 | 30.5 | 18.4 | 7.8 | 10.2 | 1.02 |
| Butterworth, re-tuned on the same sim logs | 0.836 | 0.6 | -2.01 | 14.8 | 0.41 | 31.5 | 16.7 | 6.3 | 9.5 | 1.36 |
| learned, command history only | 0.803 | 0.3 | -2.11 | 10.6 | 0.44 | 20.5 | 9.9 | 7.3 | 6.1 | 1.88 |
| learned, decoder probs only | 0.908 | 0.2 | -2.32 | 20.7 | 0.57 | 39.7 | 19.0 | 4.9 | 4.1 | 0.51 |
| learned, probs + command (deployed) | 0.926 | 0.3 | -1.93 | 23.9 | 0.53 | 46.2 | 22.3 | 6.3 | 4.4 | 0.58 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.041 | [-0.106, +0.020] |  |
| learned - reduced | correct direction % | -0.771 | [-8.288, +8.588] |  |
| learned - reduced | direction precision | +0.015 | [-0.178, +0.224] |  |
| learned - reduced | moving during cue % | +0.422 | [-6.845, +9.751] |  |
| learned - reduced | wrong direction % | +1.193 | [-3.354, +6.907] |  |
| learned - reduced | latency s | +0.237 | [-0.043, +0.560] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.400, +0.100] |  |
| learned - reduced | RMS jerk | -1.044 | [-6.898, +4.687] |  |
| learned - raw | tracking NRMSE | -0.126 | [-0.203, -0.049] | ✓ |
| learned - raw | correct direction % | -3.281 | [-10.953, +5.430] |  |
| learned - raw | direction precision | +0.199 | [-0.030, +0.391] |  |
| learned - raw | moving during cue % | -18.597 | [-28.163, -8.179] | ✗ |
| learned - raw | wrong direction % | -15.317 | [-23.977, -5.770] | ✓ |
| learned - raw | latency s | +0.505 | [-0.595, +1.290] |  |
| learned - raw | false starts / trial | -0.133 | [-0.467, +0.167] |  |
| learned - raw | RMS jerk | -101.601 | [-123.754, -78.271] | ✓ |
| reduced - raw | tracking NRMSE | -0.085 | [-0.124, -0.047] | ✓ |
| reduced - raw | correct direction % | -2.510 | [-7.295, +2.468] |  |
| reduced - raw | direction precision | +0.113 | [-0.017, +0.253] |  |
| reduced - raw | moving during cue % | -19.019 | [-26.334, -12.002] | ✗ |
| reduced - raw | wrong direction % | -16.509 | [-22.261, -10.808] | ✓ |
| reduced - raw | latency s | +0.886 | [+0.363, +1.366] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.300, +0.267] |  |
| reduced - raw | RMS jerk | -100.557 | [-122.747, -77.630] | ✓ |

One subject (S068), two held-out runs, simulation only.
