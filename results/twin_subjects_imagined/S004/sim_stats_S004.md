# Fair comparison and trial-level statistics - S004 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 145.1 | -3.53 | 17.5 | 0.31 | 55.8 | 38.3 | 9.3 | 28.6 | 1.75 |
| Butterworth, Phase 5 params | 0.853 | 1.9 | -2.39 | 13.3 | 0.29 | 44.7 | 31.5 | 9.8 | 17.7 | 2.02 |
| Butterworth, re-tuned on the same sim logs | 0.876 | 1.5 | -2.20 | 12.8 | 0.27 | 45.5 | 32.7 | 7.3 | 17.7 | 2.29 |
| learned, command history only | 0.750 | 0.4 | -1.92 | 7.6 | 0.40 | 19.4 | 11.8 | 3.4 | 3.4 | 1.56 |
| learned, decoder probs only | 0.746 | 0.5 | -2.02 | 14.1 | 0.35 | 31.4 | 17.3 | 2.4 | 5.1 | 1.24 |
| learned, probs + command (deployed) | 0.764 | 0.6 | -2.06 | 20.2 | 0.42 | 43.1 | 22.9 | 4.4 | 8.2 | 1.98 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.133 | [-0.184, -0.080] | ✓ |
| learned - reduced | correct direction % | +5.774 | [-0.548, +13.258] |  |
| learned - reduced | direction precision | +0.123 | [+0.033, +0.219] | ✓ |
| learned - reduced | moving during cue % | -10.611 | [-21.388, +0.089] |  |
| learned - reduced | wrong direction % | -16.386 | [-24.000, -9.644] | ✓ |
| learned - reduced | latency s | -0.032 | [-0.608, +0.707] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.600, -0.200] | ✓ |
| learned - reduced | RMS jerk | -11.206 | [-19.526, -2.834] | ✓ |
| learned - raw | tracking NRMSE | -0.177 | [-0.234, -0.119] | ✓ |
| learned - raw | correct direction % | +1.152 | [-6.171, +9.479] |  |
| learned - raw | direction precision | +0.090 | [-0.009, +0.197] |  |
| learned - raw | moving during cue % | -20.350 | [-31.902, -8.985] | ✗ |
| learned - raw | wrong direction % | -21.502 | [-30.363, -13.664] | ✓ |
| learned - raw | latency s | +0.283 | [-0.219, +0.921] |  |
| learned - raw | false starts / trial | -0.400 | [-0.700, -0.133] | ✓ |
| learned - raw | RMS jerk | -120.291 | [-136.781, -103.036] | ✓ |
| reduced - raw | tracking NRMSE | -0.044 | [-0.067, -0.021] | ✓ |
| reduced - raw | correct direction % | -4.623 | [-6.982, -1.982] | ✗ |
| reduced - raw | direction precision | -0.042 | [-0.089, +0.004] |  |
| reduced - raw | moving during cue % | -9.739 | [-14.072, -5.302] | ✗ |
| reduced - raw | wrong direction % | -5.116 | [-8.766, -1.276] | ✓ |
| reduced - raw | latency s | +0.475 | [+0.342, +0.643] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.333, +0.300] |  |
| reduced - raw | RMS jerk | -109.086 | [-126.294, -91.931] | ✓ |

One subject (S004), two held-out runs, simulation only.
