# Fair comparison and trial-level statistics - S050 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 148.5 | -2.74 | 21.2 | 0.38 | 55.7 | 34.5 | 5.4 | 26.9 | 2.00 |
| Butterworth, Phase 5 params | 0.902 | 3.4 | -2.53 | 17.5 | 0.40 | 44.2 | 26.6 | 11.7 | 20.1 | 2.24 |
| Butterworth, re-tuned on the same sim logs | 0.924 | 2.3 | -2.36 | 17.6 | 0.39 | 44.3 | 26.8 | 9.8 | 13.6 | 2.27 |
| learned, command history only | 1.104 | 9.2 | -2.83 | 27.9 | 0.33 | 85.8 | 57.9 | 23.9 | 32.2 | 0.87 |
| learned, decoder probs only | 0.913 | 7.2 | -2.26 | 18.6 | 0.32 | 55.3 | 36.7 | 4.9 | 12.1 | 1.68 |
| learned, probs + command (deployed) | 0.912 | 7.2 | -2.36 | 22.8 | 0.37 | 61.8 | 39.0 | 9.8 | 9.2 | 1.51 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.036 | [-0.105, +0.035] |  |
| learned - reduced | correct direction % | -3.387 | [-13.236, +6.771] |  |
| learned - reduced | direction precision | -0.080 | [-0.220, +0.053] |  |
| learned - reduced | moving during cue % | -2.802 | [-18.044, +13.339] |  |
| learned - reduced | wrong direction % | +0.585 | [-10.605, +12.102] |  |
| learned - reduced | latency s | +0.110 | [-1.023, +1.270] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.633, +0.133] |  |
| learned - reduced | RMS jerk | +2.352 | [-6.646, +11.301] |  |
| learned - raw | tracking NRMSE | -0.085 | [-0.154, -0.012] | ✓ |
| learned - raw | correct direction % | -5.603 | [-14.948, +4.525] |  |
| learned - raw | direction precision | -0.072 | [-0.200, +0.053] |  |
| learned - raw | moving during cue % | -14.350 | [-30.198, +2.466] |  |
| learned - raw | wrong direction % | -8.747 | [-20.640, +3.474] |  |
| learned - raw | latency s | +0.126 | [-0.771, +0.997] |  |
| learned - raw | false starts / trial | +0.100 | [-0.200, +0.400] |  |
| learned - raw | RMS jerk | -107.659 | [-126.764, -87.595] | ✓ |
| reduced - raw | tracking NRMSE | -0.048 | [-0.077, -0.021] | ✓ |
| reduced - raw | correct direction % | -2.215 | [-5.137, +0.991] |  |
| reduced - raw | direction precision | +0.019 | [-0.028, +0.068] |  |
| reduced - raw | moving during cue % | -11.548 | [-15.256, -7.874] | ✗ |
| reduced - raw | wrong direction % | -9.332 | [-12.713, -6.186] | ✓ |
| reduced - raw | latency s | +0.257 | [-0.003, +0.519] |  |
| reduced - raw | false starts / trial | +0.333 | [+0.133, +0.567] | ✗ |
| reduced - raw | RMS jerk | -110.011 | [-128.468, -90.656] | ✓ |

One subject (S050), two held-out runs, simulation only.
