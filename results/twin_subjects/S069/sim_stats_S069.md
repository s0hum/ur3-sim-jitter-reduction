# Fair comparison and trial-level statistics - S069 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.853 | 114.9 | -2.60 | 18.5 | 0.43 | 42.0 | 23.5 | 4.4 | 17.7 | 1.94 |
| Butterworth, Phase 5 params | 0.837 | 2.6 | -2.31 | 14.7 | 0.43 | 35.1 | 20.4 | 6.8 | 13.6 | 2.38 |
| Butterworth, re-tuned on the same sim logs | 0.837 | 2.6 | -2.31 | 14.7 | 0.43 | 35.1 | 20.4 | 6.8 | 13.6 | 2.38 |
| learned, command history only | 0.713 | 0.3 | -1.64 | 0.4 | 0.50 | 1.1 | 0.7 | 1.0 | 0.5 | 3.42 |
| learned, decoder probs only | 0.790 | 0.4 | -1.96 | 2.7 | 0.35 | 27.2 | 24.5 | 0.5 | 1.9 | 1.48 |
| learned, probs + command (deployed) | 0.789 | 0.5 | -1.85 | 2.6 | 0.42 | 25.4 | 22.8 | 2.4 | 3.4 | 1.79 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.046 | [-0.105, +0.015] |  |
| learned - reduced | correct direction % | -11.612 | [-17.053, -6.702] | ✗ |
| learned - reduced | direction precision | -0.269 | [-0.458, -0.103] | ✗ |
| learned - reduced | moving during cue % | -13.068 | [-23.296, -3.160] | ✗ |
| learned - reduced | wrong direction % | -1.456 | [-11.318, +8.450] |  |
| learned - reduced | latency s | +0.525 | [-0.815, +2.150] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.600, +0.000] |  |
| learned - reduced | RMS jerk | -12.258 | [-19.045, -5.275] | ✓ |
| learned - raw | tracking NRMSE | -0.060 | [-0.124, +0.005] |  |
| learned - raw | correct direction % | -15.335 | [-21.475, -9.540] | ✗ |
| learned - raw | direction precision | -0.272 | [-0.448, -0.098] | ✗ |
| learned - raw | moving during cue % | -20.659 | [-32.157, -9.229] | ✗ |
| learned - raw | wrong direction % | -5.325 | [-16.441, +5.539] |  |
| learned - raw | latency s | +0.945 | [-0.395, +2.570] |  |
| learned - raw | false starts / trial | -0.167 | [-0.400, +0.067] |  |
| learned - raw | RMS jerk | -95.237 | [-112.261, -78.065] | ✓ |
| reduced - raw | tracking NRMSE | -0.015 | [-0.036, +0.009] |  |
| reduced - raw | correct direction % | -3.723 | [-6.926, -0.653] | ✗ |
| reduced - raw | direction precision | -0.008 | [-0.072, +0.060] |  |
| reduced - raw | moving during cue % | -7.592 | [-11.204, -3.933] | ✗ |
| reduced - raw | wrong direction % | -3.869 | [-6.587, -1.247] | ✓ |
| reduced - raw | latency s | +0.513 | [+0.375, +0.726] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.033, +0.301] |  |
| reduced - raw | RMS jerk | -82.979 | [-99.257, -67.062] | ✓ |

One subject (S069), two held-out runs, simulation only.
