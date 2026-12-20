# Fair comparison and trial-level statistics - S097 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.082 | 182.6 | -2.76 | 27.8 | 0.34 | 84.2 | 56.4 | 17.6 | 48.7 | 0.62 |
| Butterworth, Phase 5 params | 0.997 | 2.4 | -2.52 | 25.0 | 0.34 | 74.5 | 49.5 | 20.5 | 27.1 | 0.09 |
| Butterworth, re-tuned on the same sim logs | 0.997 | 2.4 | -2.52 | 25.0 | 0.34 | 74.5 | 49.5 | 20.5 | 27.1 | 0.09 |
| learned, command history only | 0.951 | 0.5 | -2.14 | 11.5 | 0.23 | 53.1 | 41.6 | 13.2 | 13.1 | 0.57 |
| learned, decoder probs only | 1.052 | 0.4 | -2.34 | 6.5 | 0.10 | 67.5 | 61.0 | 11.7 | 9.0 | 0.55 |
| learned, probs + command (deployed) | 1.007 | 0.5 | -2.24 | 10.5 | 0.15 | 67.5 | 57.0 | 13.7 | 12.4 | 0.41 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.137 | [-0.234, -0.039] | ✓ |
| learned - reduced | correct direction % | -24.787 | [-38.213, -11.383] | ✗ |
| learned - reduced | direction precision | -0.170 | [-0.355, +0.026] |  |
| learned - reduced | moving during cue % | -45.193 | [-56.394, -33.368] | ✗ |
| learned - reduced | wrong direction % | -20.406 | [-33.304, -7.112] | ✓ |
| learned - reduced | latency s | -2.200 | [-3.120, -0.420] | ✓ |
| learned - reduced | false starts / trial | -0.400 | [-0.800, +0.000] |  |
| learned - reduced | RMS jerk | -7.280 | [-17.057, +2.681] |  |
| learned - raw | tracking NRMSE | -0.207 | [-0.287, -0.129] | ✓ |
| learned - raw | correct direction % | -21.454 | [-32.245, -11.153] | ✗ |
| learned - raw | direction precision | -0.152 | [-0.301, +0.007] |  |
| learned - raw | moving during cue % | -47.069 | [-56.433, -37.425] | ✗ |
| learned - raw | wrong direction % | -25.615 | [-37.104, -14.093] | ✓ |
| learned - raw | latency s | -1.192 | [-1.884, -0.500] | ✓ |
| learned - raw | false starts / trial | -0.433 | [-0.967, +0.067] |  |
| learned - raw | RMS jerk | -151.136 | [-167.743, -134.197] | ✓ |
| reduced - raw | tracking NRMSE | -0.071 | [-0.117, -0.024] | ✓ |
| reduced - raw | correct direction % | +3.333 | [-2.388, +9.073] |  |
| reduced - raw | direction precision | +0.020 | [-0.044, +0.085] |  |
| reduced - raw | moving during cue % | -1.876 | [-6.257, +3.271] |  |
| reduced - raw | wrong direction % | -5.209 | [-11.371, +1.113] |  |
| reduced - raw | latency s | +0.384 | [+0.002, +0.731] | ✗ |
| reduced - raw | false starts / trial | -0.033 | [-0.600, +0.500] |  |
| reduced - raw | RMS jerk | -143.856 | [-161.664, -125.851] | ✓ |

One subject (S097), two held-out runs, simulation only.
