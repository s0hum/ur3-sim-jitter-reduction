# Fair comparison and trial-level statistics - S026 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 148.5 | -2.63 | 17.4 | 0.32 | 59.6 | 42.1 | 4.9 | 24.7 | 0.62 |
| Butterworth, Phase 5 params | 0.870 | 0.5 | -2.07 | 11.3 | 0.33 | 40.2 | 29.0 | 9.8 | 9.5 | 1.38 |
| Butterworth, re-tuned on the same sim logs | 0.894 | 0.4 | -2.06 | 11.8 | 0.32 | 43.1 | 31.4 | 9.8 | 8.7 | 1.26 |
| learned, command history only | 0.881 | 0.3 | -1.92 | 8.8 | 0.28 | 37.6 | 28.8 | 7.8 | 5.8 | 1.65 |
| learned, decoder probs only | 0.997 | 0.3 | -2.42 | 15.3 | 0.28 | 61.1 | 45.7 | 10.2 | 4.4 | 1.60 |
| learned, probs + command (deployed) | 0.995 | 0.3 | -2.38 | 15.8 | 0.30 | 61.0 | 45.2 | 10.7 | 7.3 | 1.70 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.014 | [-0.043, +0.013] |  |
| learned - reduced | correct direction % | -1.507 | [-2.888, -0.395] | ✗ |
| learned - reduced | direction precision | +0.035 | [-0.018, +0.108] |  |
| learned - reduced | moving during cue % | -4.089 | [-9.027, +0.112] |  |
| learned - reduced | wrong direction % | -2.582 | [-7.452, +1.456] |  |
| learned - reduced | latency s | -0.109 | [-1.076, +0.453] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.233, +0.033] |  |
| learned - reduced | RMS jerk | +0.467 | [-4.108, +5.421] |  |
| learned - raw | tracking NRMSE | -0.125 | [-0.191, -0.069] | ✓ |
| learned - raw | correct direction % | -8.349 | [-12.841, -4.458] | ✗ |
| learned - raw | direction precision | +0.029 | [-0.077, +0.144] |  |
| learned - raw | moving during cue % | -28.149 | [-36.947, -20.532] | ✗ |
| learned - raw | wrong direction % | -19.801 | [-27.695, -12.504] | ✓ |
| learned - raw | latency s | +0.904 | [+0.033, +1.513] | ✗ |
| learned - raw | false starts / trial | +0.333 | [+0.033, +0.633] | ✗ |
| learned - raw | RMS jerk | -106.495 | [-131.507, -82.423] | ✓ |
| reduced - raw | tracking NRMSE | -0.111 | [-0.157, -0.070] | ✓ |
| reduced - raw | correct direction % | -6.842 | [-10.842, -3.538] | ✗ |
| reduced - raw | direction precision | -0.012 | [-0.081, +0.048] |  |
| reduced - raw | moving during cue % | -24.061 | [-30.713, -17.827] | ✗ |
| reduced - raw | wrong direction % | -17.218 | [-23.232, -11.641] | ✓ |
| reduced - raw | latency s | +1.013 | [+0.713, +1.233] | ✗ |
| reduced - raw | false starts / trial | +0.433 | [+0.100, +0.767] | ✗ |
| reduced - raw | RMS jerk | -106.962 | [-131.790, -83.180] | ✓ |

One subject (S026), two held-out runs, simulation only.
