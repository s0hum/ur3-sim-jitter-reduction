# Fair comparison and trial-level statistics - S065 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 134.9 | -2.78 | 14.6 | 0.32 | 48.9 | 34.3 | 9.3 | 21.9 | 1.69 |
| Butterworth, Phase 5 params | 0.855 | 3.0 | -2.15 | 11.2 | 0.33 | 37.4 | 26.2 | 14.5 | 15.3 | 2.11 |
| Butterworth, re-tuned on the same sim logs | 0.853 | 3.0 | -2.19 | 12.2 | 0.33 | 39.5 | 27.3 | 14.0 | 15.3 | 1.93 |
| learned, command history only | 1.083 | 8.4 | -2.60 | 26.1 | 0.30 | 87.7 | 61.5 | 19.6 | 28.9 | 0.77 |
| learned, decoder probs only | 0.777 | 5.7 | -2.11 | 8.6 | 0.42 | 22.3 | 13.7 | 8.4 | 10.7 | 2.12 |
| learned, probs + command (deployed) | 0.793 | 6.7 | -2.33 | 9.8 | 0.40 | 24.8 | 15.0 | 10.7 | 13.1 | 1.78 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.033 | [-0.110, +0.046] |  |
| learned - reduced | correct direction % | -1.370 | [-8.486, +5.315] |  |
| learned - reduced | direction precision | +0.028 | [-0.210, +0.273] |  |
| learned - reduced | moving during cue % | -7.854 | [-18.943, +2.886] |  |
| learned - reduced | wrong direction % | -6.484 | [-18.606, +5.147] |  |
| learned - reduced | latency s | -1.160 | [-2.163, -0.147] | ✓ |
| learned - reduced | false starts / trial | +0.100 | [-0.333, +0.600] |  |
| learned - reduced | RMS jerk | -6.217 | [-12.546, -0.503] | ✓ |
| learned - raw | tracking NRMSE | -0.058 | [-0.134, +0.021] |  |
| learned - raw | correct direction % | -6.364 | [-14.852, +1.654] |  |
| learned - raw | direction precision | +0.002 | [-0.209, +0.216] |  |
| learned - raw | moving during cue % | -21.044 | [-33.976, -8.719] | ✗ |
| learned - raw | wrong direction % | -14.679 | [-28.727, -1.137] | ✓ |
| learned - raw | latency s | -0.042 | [-0.747, +0.656] |  |
| learned - raw | false starts / trial | +0.200 | [-0.200, +0.667] |  |
| learned - raw | RMS jerk | -106.901 | [-125.258, -87.216] | ✓ |
| reduced - raw | tracking NRMSE | -0.025 | [-0.039, -0.010] | ✓ |
| reduced - raw | correct direction % | -4.994 | [-7.798, -2.540] | ✗ |
| reduced - raw | direction precision | +0.021 | [-0.018, +0.061] |  |
| reduced - raw | moving during cue % | -13.190 | [-16.975, -9.483] | ✗ |
| reduced - raw | wrong direction % | -8.196 | [-11.157, -5.213] | ✓ |
| reduced - raw | latency s | +0.913 | [+0.560, +1.378] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.233, +0.433] |  |
| reduced - raw | RMS jerk | -100.684 | [-119.476, -81.672] | ✓ |

One subject (S065), two held-out runs, simulation only.
