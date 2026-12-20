# Fair comparison and trial-level statistics - S093 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 112.6 | -2.87 | 33.0 | 0.51 | 62.6 | 29.6 | 11.7 | 18.4 | 0.88 |
| Butterworth, Phase 5 params | 0.865 | 0.9 | -2.43 | 30.8 | 0.51 | 58.5 | 27.7 | 12.7 | 12.8 | 1.29 |
| Butterworth, re-tuned on the same sim logs | 0.843 | 0.4 | -2.51 | 28.5 | 0.49 | 56.1 | 27.6 | 10.2 | 12.1 | 1.52 |
| learned, command history only | 0.962 | 9.1 | -2.93 | 32.5 | 0.44 | 73.0 | 40.4 | 20.5 | 33.5 | 0.78 |
| learned, decoder probs only | 1.028 | 7.4 | -2.52 | 46.2 | 0.47 | 98.6 | 52.4 | 13.2 | 23.0 | 0.72 |
| learned, probs + command (deployed) | 1.026 | 8.4 | -2.54 | 46.3 | 0.47 | 97.8 | 51.5 | 16.6 | 27.9 | 0.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.088 | [+0.044, +0.129] | ✗ |
| learned - reduced | correct direction % | -0.936 | [-7.528, +5.936] |  |
| learned - reduced | direction precision | -0.059 | [-0.153, +0.036] |  |
| learned - reduced | moving during cue % | +9.883 | [+2.649, +17.382] | ✓ |
| learned - reduced | wrong direction % | +10.819 | [+4.517, +16.812] | ✗ |
| learned - reduced | latency s | -0.073 | [-0.542, +0.448] |  |
| learned - reduced | false starts / trial | +0.400 | [+0.033, +0.767] | ✗ |
| learned - reduced | RMS jerk | +8.317 | [+2.922, +13.699] | ✗ |
| learned - raw | tracking NRMSE | +0.062 | [+0.012, +0.111] | ✗ |
| learned - raw | correct direction % | -4.387 | [-11.704, +2.918] |  |
| learned - raw | direction precision | -0.088 | [-0.186, +0.010] |  |
| learned - raw | moving during cue % | +5.300 | [-2.313, +13.338] |  |
| learned - raw | wrong direction % | +9.687 | [+3.525, +15.598] | ✗ |
| learned - raw | latency s | +0.327 | [-0.160, +0.885] |  |
| learned - raw | false starts / trial | +0.467 | [+0.067, +0.833] | ✗ |
| learned - raw | RMS jerk | -57.482 | [-75.882, -39.946] | ✓ |
| reduced - raw | tracking NRMSE | -0.026 | [-0.067, +0.016] |  |
| reduced - raw | correct direction % | -3.451 | [-7.285, +0.214] |  |
| reduced - raw | direction precision | -0.005 | [-0.059, +0.057] |  |
| reduced - raw | moving during cue % | -4.583 | [-9.121, -0.192] | ✗ |
| reduced - raw | wrong direction % | -1.132 | [-5.587, +3.136] |  |
| reduced - raw | latency s | +0.418 | [+0.148, +0.644] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.267, +0.367] |  |
| reduced - raw | RMS jerk | -65.798 | [-83.631, -49.062] | ✓ |

One subject (S093), two held-out runs, simulation only.
