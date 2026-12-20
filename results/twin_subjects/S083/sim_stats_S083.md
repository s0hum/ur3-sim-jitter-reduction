# Fair comparison and trial-level statistics - S083 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.782 | 106.7 | -2.31 | 29.2 | 0.55 | 49.1 | 19.9 | 0.9 | 16.7 | 1.75 |
| Butterworth, Phase 5 params | 0.760 | 1.4 | -2.05 | 24.9 | 0.59 | 40.1 | 15.3 | 3.7 | 11.7 | 2.00 |
| Butterworth, re-tuned on the same sim logs | 0.760 | 1.4 | -2.05 | 24.9 | 0.59 | 40.1 | 15.3 | 3.7 | 11.7 | 2.00 |
| learned, command history only | 0.741 | 0.3 | -1.74 | 22.0 | 0.65 | 33.2 | 11.2 | 2.8 | 7.9 | 2.58 |
| learned, decoder probs only | 0.730 | 0.3 | -1.99 | 49.9 | 0.82 | 60.2 | 10.3 | 6.5 | 10.3 | 1.95 |
| learned, probs + command (deployed) | 0.726 | 0.3 | -2.02 | 51.7 | 0.81 | 63.2 | 11.5 | 7.0 | 10.7 | 1.95 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.068 | [-0.154, +0.012] |  |
| learned - reduced | correct direction % | +24.063 | [+10.701, +37.276] | ✓ |
| learned - reduced | direction precision | +0.183 | [+0.002, +0.363] | ✓ |
| learned - reduced | moving during cue % | +18.931 | [+6.335, +31.765] | ✓ |
| learned - reduced | wrong direction % | -5.132 | [-14.182, +3.606] |  |
| learned - reduced | latency s | -0.546 | [-1.198, +0.018] |  |
| learned - reduced | false starts / trial | +0.300 | [+0.067, +0.533] | ✗ |
| learned - reduced | RMS jerk | +2.132 | [-5.334, +9.674] |  |
| learned - raw | tracking NRMSE | -0.076 | [-0.165, +0.008] |  |
| learned - raw | correct direction % | +16.919 | [+2.874, +30.836] | ✓ |
| learned - raw | direction precision | +0.170 | [-0.010, +0.348] |  |
| learned - raw | moving during cue % | +6.539 | [-7.084, +20.444] |  |
| learned - raw | wrong direction % | -10.380 | [-20.989, -0.314] | ✓ |
| learned - raw | latency s | -0.132 | [-0.689, +0.366] |  |
| learned - raw | false starts / trial | +0.500 | [+0.300, +0.700] | ✗ |
| learned - raw | RMS jerk | -77.882 | [-94.776, -61.245] | ✓ |
| reduced - raw | tracking NRMSE | -0.008 | [-0.025, +0.010] |  |
| reduced - raw | correct direction % | -7.144 | [-9.842, -4.631] | ✗ |
| reduced - raw | direction precision | -0.018 | [-0.052, +0.018] |  |
| reduced - raw | moving during cue % | -12.392 | [-15.993, -9.021] | ✗ |
| reduced - raw | wrong direction % | -5.248 | [-8.114, -2.643] | ✓ |
| reduced - raw | latency s | +0.591 | [+0.419, +0.811] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [+0.067, +0.333] | ✗ |
| reduced - raw | RMS jerk | -80.014 | [-99.119, -60.993] | ✓ |

One subject (S083), two held-out runs, simulation only.
