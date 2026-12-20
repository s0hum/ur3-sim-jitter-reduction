# Fair comparison and trial-level statistics - S037 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 116.5 | -2.56 | 13.7 | 0.33 | 41.0 | 27.2 | 4.9 | 17.5 | 2.12 |
| Butterworth, Phase 5 params | 0.814 | 2.6 | -2.12 | 11.4 | 0.32 | 34.5 | 23.1 | 7.8 | 14.1 | 2.42 |
| Butterworth, re-tuned on the same sim logs | 0.803 | 1.5 | -2.02 | 10.6 | 0.32 | 32.6 | 22.0 | 8.3 | 11.2 | 2.01 |
| learned, command history only | 0.978 | 7.0 | -2.32 | 7.8 | 0.18 | 43.9 | 36.1 | 12.2 | 22.1 | 2.25 |
| learned, decoder probs only | 0.842 | 5.3 | -2.22 | 20.3 | 0.36 | 54.4 | 34.2 | 4.9 | 9.5 | 1.25 |
| learned, probs + command (deployed) | 0.919 | 6.5 | -2.28 | 20.8 | 0.33 | 63.8 | 43.1 | 7.3 | 16.0 | 1.22 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.010 | [-0.070, +0.098] |  |
| learned - reduced | correct direction % | -0.936 | [-10.221, +9.304] |  |
| learned - reduced | direction precision | -0.214 | [-0.438, +0.004] |  |
| learned - reduced | moving during cue % | +4.895 | [-10.259, +21.080] |  |
| learned - reduced | wrong direction % | +5.831 | [-6.647, +18.568] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.367, +0.200] |  |
| learned - reduced | RMS jerk | -1.807 | [-10.245, +6.877] |  |
| learned - raw | tracking NRMSE | -0.007 | [-0.083, +0.077] |  |
| learned - raw | correct direction % | -4.084 | [-13.761, +6.410] |  |
| learned - raw | direction precision | -0.144 | [-0.348, +0.064] |  |
| learned - raw | moving during cue % | -5.069 | [-20.575, +12.000] |  |
| learned - raw | wrong direction % | -0.984 | [-13.294, +12.109] |  |
| learned - raw | latency s | -1.756 | [-2.596, -0.924] | ✓ |
| learned - raw | false starts / trial | +0.100 | [-0.133, +0.367] |  |
| learned - raw | RMS jerk | -81.496 | [-99.046, -63.754] | ✓ |
| reduced - raw | tracking NRMSE | -0.017 | [-0.032, -0.001] | ✓ |
| reduced - raw | correct direction % | -3.149 | [-5.371, -1.011] | ✗ |
| reduced - raw | direction precision | +0.021 | [-0.027, +0.072] |  |
| reduced - raw | moving during cue % | -9.964 | [-14.622, -5.706] | ✗ |
| reduced - raw | wrong direction % | -6.815 | [-10.644, -3.402] | ✓ |
| reduced - raw | latency s | +0.622 | [+0.402, +0.913] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [+0.000, +0.400] |  |
| reduced - raw | RMS jerk | -79.689 | [-97.439, -62.079] | ✓ |

One subject (S037), two held-out runs, simulation only.
