# Fair comparison and trial-level statistics - S091 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 142.9 | -2.77 | 15.8 | 0.25 | 51.1 | 35.3 | 4.4 | 24.2 | 1.00 |
| Butterworth, Phase 5 params | 0.921 | 1.1 | -2.51 | 11.9 | 0.26 | 37.6 | 25.7 | 15.1 | 12.1 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 0.898 | 0.4 | -2.36 | 11.2 | 0.26 | 34.9 | 23.6 | 12.7 | 10.4 | 0.00 |
| learned, command history only | 0.843 | 0.4 | -1.98 | 15.7 | 0.34 | 35.3 | 19.6 | 11.7 | 8.0 | 0.10 |
| learned, decoder probs only | 1.034 | 0.5 | -2.30 | 28.0 | 0.34 | 85.3 | 57.3 | 12.2 | 7.8 | 0.00 |
| learned, probs + command (deployed) | 1.036 | 0.4 | -2.27 | 28.3 | 0.35 | 85.1 | 56.8 | 11.7 | 8.7 | 0.02 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.100 | [+0.034, +0.165] | ✗ |
| learned - reduced | correct direction % | +1.398 | [-5.980, +8.376] |  |
| learned - reduced | direction precision | +0.031 | [-0.011, +0.075] |  |
| learned - reduced | moving during cue % | +26.314 | [+12.107, +40.404] | ✓ |
| learned - reduced | wrong direction % | +24.916 | [+13.263, +36.952] | ✗ |
| learned - reduced | latency s | -0.431 | [-1.296, +0.193] |  |
| learned - reduced | false starts / trial | +0.367 | [+0.033, +0.700] | ✗ |
| learned - reduced | RMS jerk | +7.406 | [-2.017, +16.604] |  |
| learned - raw | tracking NRMSE | -0.022 | [-0.109, +0.064] |  |
| learned - raw | correct direction % | +0.413 | [-6.718, +7.922] |  |
| learned - raw | direction precision | +0.049 | [-0.073, +0.153] |  |
| learned - raw | moving during cue % | +8.189 | [-7.097, +23.702] |  |
| learned - raw | wrong direction % | +7.776 | [-5.143, +21.759] |  |
| learned - raw | latency s | -0.015 | [-0.589, +0.537] |  |
| learned - raw | false starts / trial | +0.833 | [+0.500, +1.167] | ✗ |
| learned - raw | RMS jerk | -93.657 | [-111.816, -74.261] | ✓ |
| reduced - raw | tracking NRMSE | -0.121 | [-0.169, -0.075] | ✓ |
| reduced - raw | correct direction % | -0.985 | [-6.209, +4.337] |  |
| reduced - raw | direction precision | +0.094 | [-0.017, +0.202] |  |
| reduced - raw | moving during cue % | -18.124 | [-25.424, -10.872] | ✗ |
| reduced - raw | wrong direction % | -17.140 | [-23.256, -11.007] | ✓ |
| reduced - raw | latency s | +0.689 | [+0.265, +1.182] | ✗ |
| reduced - raw | false starts / trial | +0.467 | [+0.200, +0.733] | ✗ |
| reduced - raw | RMS jerk | -101.064 | [-118.487, -82.018] | ✓ |

One subject (S091), two held-out runs, simulation only.
