# Fair comparison and trial-level statistics - S105 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.695 | 104.4 | -2.48 | 46.7 | 0.79 | 59.6 | 12.8 | 3.9 | 15.3 | 1.88 |
| Butterworth, Phase 5 params | 0.690 | 1.4 | -2.05 | 40.6 | 0.79 | 51.8 | 11.2 | 3.4 | 12.1 | 2.33 |
| Butterworth, re-tuned on the same sim logs | 0.692 | 0.8 | -1.94 | 38.0 | 0.79 | 48.5 | 10.5 | 2.9 | 11.6 | 2.47 |
| learned, command history only | 0.686 | 0.2 | -1.79 | 22.2 | 0.85 | 27.1 | 4.9 | 2.0 | 6.8 | 2.95 |
| learned, decoder probs only | 0.623 | 0.2 | -1.80 | 47.6 | 0.89 | 52.4 | 4.8 | 2.0 | 5.8 | 1.96 |
| learned, probs + command (deployed) | 0.601 | 0.2 | -1.82 | 48.7 | 0.93 | 51.5 | 2.8 | 2.4 | 6.1 | 1.85 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.122 | [-0.202, -0.051] | ✓ |
| learned - reduced | correct direction % | +2.180 | [-9.058, +14.142] |  |
| learned - reduced | direction precision | +0.057 | [-0.088, +0.202] |  |
| learned - reduced | moving during cue % | -5.560 | [-14.560, +3.386] |  |
| learned - reduced | wrong direction % | -7.740 | [-13.780, -1.849] | ✓ |
| learned - reduced | latency s | -0.278 | [-0.684, +0.087] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.333, +0.067] |  |
| learned - reduced | RMS jerk | +2.074 | [-4.280, +8.592] |  |
| learned - raw | tracking NRMSE | -0.122 | [-0.205, -0.048] | ✓ |
| learned - raw | correct direction % | -5.353 | [-16.727, +6.669] |  |
| learned - raw | direction precision | +0.055 | [-0.082, +0.187] |  |
| learned - raw | moving during cue % | -15.328 | [-25.060, -5.892] | ✗ |
| learned - raw | wrong direction % | -9.975 | [-16.254, -3.728] | ✓ |
| learned - raw | latency s | -0.050 | [-0.538, +0.385] |  |
| learned - raw | false starts / trial | -0.133 | [-0.367, +0.100] |  |
| learned - raw | RMS jerk | -78.271 | [-94.301, -61.689] | ✓ |
| reduced - raw | tracking NRMSE | -0.000 | [-0.017, +0.015] |  |
| reduced - raw | correct direction % | -7.533 | [-8.847, -6.148] | ✗ |
| reduced - raw | direction precision | -0.002 | [-0.026, +0.022] |  |
| reduced - raw | moving during cue % | -9.768 | [-12.289, -7.484] | ✗ |
| reduced - raw | wrong direction % | -2.236 | [-3.864, -0.933] | ✓ |
| reduced - raw | latency s | +0.311 | [+0.159, +0.407] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.200, +0.200] |  |
| reduced - raw | RMS jerk | -80.345 | [-96.630, -63.906] | ✓ |

One subject (S105), two held-out runs, simulation only.
