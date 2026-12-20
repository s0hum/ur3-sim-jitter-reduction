# Fair comparison and trial-level statistics - S061 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 163.7 | -2.80 | 30.7 | 0.41 | 76.7 | 46.0 | 12.1 | 37.0 | 0.93 |
| Butterworth, Phase 5 params | 0.963 | 3.7 | -2.68 | 29.2 | 0.42 | 70.9 | 41.7 | 24.3 | 31.0 | 0.93 |
| Butterworth, re-tuned on the same sim logs | 0.924 | 1.3 | -2.61 | 26.4 | 0.42 | 64.2 | 37.8 | 15.4 | 21.9 | 1.11 |
| learned, command history only | 0.764 | 0.3 | -2.25 | 6.4 | 0.52 | 10.6 | 4.2 | 4.2 | 1.9 | 2.19 |
| learned, decoder probs only | 0.968 | 0.4 | -2.17 | 22.2 | 0.33 | 64.8 | 42.6 | 8.4 | 6.4 | 0.60 |
| learned, probs + command (deployed) | 0.942 | 0.4 | -2.47 | 22.4 | 0.37 | 59.7 | 37.3 | 8.4 | 9.1 | 1.24 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.109 | [-0.206, -0.013] | ✓ |
| learned - reduced | correct direction % | -14.758 | [-25.634, -2.874] | ✗ |
| learned - reduced | direction precision | -0.217 | [-0.457, +0.036] |  |
| learned - reduced | moving during cue % | -31.194 | [-42.836, -19.295] | ✗ |
| learned - reduced | wrong direction % | -16.437 | [-30.033, -2.616] | ✓ |
| learned - reduced | latency s | +0.230 | [-1.397, +1.873] |  |
| learned - reduced | false starts / trial | -0.733 | [-1.233, -0.233] | ✓ |
| learned - reduced | RMS jerk | -11.523 | [-21.917, -0.850] | ✓ |
| learned - raw | tracking NRMSE | -0.185 | [-0.274, -0.092] | ✓ |
| learned - raw | correct direction % | -19.373 | [-30.785, -7.639] | ✗ |
| learned - raw | direction precision | -0.203 | [-0.417, +0.019] |  |
| learned - raw | moving during cue % | -47.499 | [-59.664, -35.267] | ✗ |
| learned - raw | wrong direction % | -28.126 | [-42.564, -13.241] | ✓ |
| learned - raw | latency s | -0.183 | [-1.737, +1.543] |  |
| learned - raw | false starts / trial | -0.100 | [-0.433, +0.233] |  |
| learned - raw | RMS jerk | -138.282 | [-150.163, -125.873] | ✓ |
| reduced - raw | tracking NRMSE | -0.075 | [-0.102, -0.044] | ✓ |
| reduced - raw | correct direction % | -4.615 | [-7.870, -1.487] | ✗ |
| reduced - raw | direction precision | +0.002 | [-0.045, +0.054] |  |
| reduced - raw | moving during cue % | -16.305 | [-21.207, -11.305] | ✗ |
| reduced - raw | wrong direction % | -11.690 | [-16.128, -7.375] | ✓ |
| reduced - raw | latency s | +0.388 | [-0.119, +0.803] |  |
| reduced - raw | false starts / trial | +0.633 | [+0.133, +1.133] | ✗ |
| reduced - raw | RMS jerk | -126.759 | [-140.979, -111.709] | ✓ |

One subject (S061), two held-out runs, simulation only.
