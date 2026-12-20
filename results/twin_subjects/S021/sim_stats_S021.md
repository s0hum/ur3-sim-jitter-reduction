# Fair comparison and trial-level statistics - S021 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 144.1 | -2.83 | 20.4 | 0.27 | 78.0 | 57.6 | 11.7 | 28.6 | 1.50 |
| Butterworth, Phase 5 params | 0.956 | 1.9 | -2.37 | 19.3 | 0.29 | 69.8 | 50.5 | 14.5 | 20.0 | 1.69 |
| Butterworth, re-tuned on the same sim logs | 0.956 | 1.9 | -2.37 | 19.3 | 0.29 | 69.8 | 50.5 | 14.5 | 20.0 | 1.69 |
| learned, command history only | 0.899 | 0.4 | -2.10 | 13.1 | 0.31 | 53.0 | 39.9 | 12.6 | 12.6 | 0.98 |
| learned, decoder probs only | 0.919 | 0.4 | -2.10 | 22.7 | 0.30 | 80.0 | 57.3 | 13.5 | 11.2 | 1.28 |
| learned, probs + command (deployed) | 0.889 | 0.4 | -2.16 | 21.1 | 0.31 | 74.6 | 53.5 | 9.8 | 11.5 | 1.29 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.118 | [-0.179, -0.054] | ✓ |
| learned - reduced | correct direction % | +3.974 | [-4.022, +12.060] |  |
| learned - reduced | direction precision | +0.025 | [-0.091, +0.156] |  |
| learned - reduced | moving during cue % | -3.487 | [-17.116, +10.142] |  |
| learned - reduced | wrong direction % | -7.461 | [-17.974, +3.362] |  |
| learned - reduced | latency s | +0.074 | [-0.780, +1.012] |  |
| learned - reduced | false starts / trial | -0.433 | [-0.867, -0.067] | ✓ |
| learned - reduced | RMS jerk | +6.539 | [-1.893, +14.553] |  |
| learned - raw | tracking NRMSE | -0.187 | [-0.251, -0.119] | ✓ |
| learned - raw | correct direction % | -1.583 | [-10.089, +7.028] |  |
| learned - raw | direction precision | -0.025 | [-0.161, +0.115] |  |
| learned - raw | moving during cue % | -19.016 | [-33.174, -4.172] | ✗ |
| learned - raw | wrong direction % | -17.434 | [-29.874, -4.260] | ✓ |
| learned - raw | latency s | +0.362 | [-0.204, +1.025] |  |
| learned - raw | false starts / trial | -0.167 | [-0.433, +0.100] |  |
| learned - raw | RMS jerk | -106.166 | [-122.252, -90.557] | ✓ |
| reduced - raw | tracking NRMSE | -0.069 | [-0.106, -0.034] | ✓ |
| reduced - raw | correct direction % | -5.557 | [-8.659, -2.924] | ✗ |
| reduced - raw | direction precision | -0.048 | [-0.114, +0.000] |  |
| reduced - raw | moving during cue % | -15.529 | [-23.028, -8.477] | ✗ |
| reduced - raw | wrong direction % | -9.973 | [-16.117, -3.943] | ✓ |
| reduced - raw | latency s | +0.180 | [-0.437, +0.636] |  |
| reduced - raw | false starts / trial | +0.267 | [-0.133, +0.733] |  |
| reduced - raw | RMS jerk | -112.705 | [-130.955, -94.143] | ✓ |

One subject (S021), two held-out runs, simulation only.
