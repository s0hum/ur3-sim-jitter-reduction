# Fair comparison and trial-level statistics - S022 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.780 | 105.8 | -2.86 | 29.3 | 0.67 | 43.6 | 14.3 | 7.0 | 14.3 | 1.75 |
| Butterworth, Phase 5 params | 0.766 | 2.3 | -2.30 | 25.9 | 0.67 | 38.5 | 12.6 | 9.3 | 12.2 | 1.99 |
| Butterworth, re-tuned on the same sim logs | 0.766 | 2.3 | -2.30 | 25.9 | 0.67 | 38.5 | 12.6 | 9.3 | 12.2 | 1.99 |
| learned, command history only | 0.756 | 0.2 | -1.69 | 10.6 | 0.49 | 16.0 | 5.4 | 4.7 | 4.3 | 3.04 |
| learned, decoder probs only | 0.885 | 0.3 | -1.91 | 29.0 | 0.39 | 65.6 | 36.5 | 6.5 | 8.3 | 2.24 |
| learned, probs + command (deployed) | 0.895 | 0.4 | -1.94 | 31.3 | 0.42 | 68.6 | 37.3 | 6.1 | 8.8 | 1.46 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.060 | [-0.038, +0.158] |  |
| learned - reduced | correct direction % | -0.115 | [-12.538, +12.716] |  |
| learned - reduced | direction precision | -0.193 | [-0.406, +0.014] |  |
| learned - reduced | moving during cue % | +21.089 | [+9.272, +32.477] | ✓ |
| learned - reduced | wrong direction % | +21.203 | [+7.951, +34.447] | ✗ |
| learned - reduced | latency s | -0.957 | [-1.703, -0.230] | ✓ |
| learned - reduced | false starts / trial | -0.300 | [-0.533, -0.067] | ✓ |
| learned - reduced | RMS jerk | +0.288 | [-9.296, +9.687] |  |
| learned - raw | tracking NRMSE | +0.051 | [-0.048, +0.147] |  |
| learned - raw | correct direction % | -3.844 | [-16.178, +9.065] |  |
| learned - raw | direction precision | -0.228 | [-0.426, -0.025] | ✗ |
| learned - raw | moving during cue % | +16.071 | [+4.753, +27.086] | ✓ |
| learned - raw | wrong direction % | +19.915 | [+7.124, +32.824] | ✗ |
| learned - raw | latency s | -0.633 | [-1.382, +0.085] |  |
| learned - raw | false starts / trial | -0.167 | [-0.433, +0.067] |  |
| learned - raw | RMS jerk | -76.245 | [-92.666, -58.793] | ✓ |
| reduced - raw | tracking NRMSE | -0.010 | [-0.032, +0.011] |  |
| reduced - raw | correct direction % | -3.729 | [-5.569, -1.904] | ✗ |
| reduced - raw | direction precision | -0.004 | [-0.050, +0.039] |  |
| reduced - raw | moving during cue % | -5.018 | [-7.407, -2.690] | ✗ |
| reduced - raw | wrong direction % | -1.289 | [-3.094, +0.622] |  |
| reduced - raw | latency s | +0.328 | [+0.275, +0.386] | ✗ |
| reduced - raw | false starts / trial | +0.133 | [-0.033, +0.333] |  |
| reduced - raw | RMS jerk | -76.533 | [-90.013, -62.796] | ✓ |

One subject (S022), two held-out runs, simulation only.
