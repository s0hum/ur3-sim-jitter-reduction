# Fair comparison and trial-level statistics - S001 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 109.6 | -2.45 | 16.7 | 0.41 | 40.8 | 24.1 | 12.1 | 16.2 | 2.37 |
| Butterworth, Phase 5 params | 0.815 | 1.4 | -2.26 | 14.5 | 0.39 | 36.7 | 22.2 | 10.7 | 10.7 | 2.58 |
| Butterworth, re-tuned on the same sim logs | 0.808 | 0.8 | -2.21 | 13.8 | 0.38 | 35.5 | 21.7 | 9.8 | 9.8 | 2.71 |
| learned, command history only | 0.760 | 0.3 | -1.99 | 6.4 | 0.55 | 18.6 | 12.2 | 5.6 | 3.8 | 1.40 |
| learned, decoder probs only | 0.806 | 0.3 | -2.18 | 27.7 | 0.46 | 54.6 | 26.9 | 9.8 | 8.3 | 0.77 |
| learned, probs + command (deployed) | 0.817 | 0.4 | -2.15 | 27.1 | 0.48 | 58.9 | 31.7 | 8.9 | 10.3 | 1.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.035 | [-0.134, +0.065] |  |
| learned - reduced | correct direction % | +10.523 | [-0.790, +22.442] |  |
| learned - reduced | direction precision | -0.056 | [-0.316, +0.215] |  |
| learned - reduced | moving during cue % | +18.369 | [+5.220, +30.793] | ✓ |
| learned - reduced | wrong direction % | +7.846 | [-6.809, +22.932] |  |
| learned - reduced | latency s | -0.758 | [-1.667, +0.053] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.267, +0.233] |  |
| learned - reduced | RMS jerk | -3.405 | [-12.438, +5.779] |  |
| learned - raw | tracking NRMSE | -0.064 | [-0.166, +0.033] |  |
| learned - raw | correct direction % | +8.569 | [-2.996, +20.517] |  |
| learned - raw | direction precision | -0.081 | [-0.335, +0.178] |  |
| learned - raw | moving during cue % | +12.576 | [-1.930, +26.609] |  |
| learned - raw | wrong direction % | +4.007 | [-11.793, +20.106] |  |
| learned - raw | latency s | -0.316 | [-1.189, +0.496] |  |
| learned - raw | false starts / trial | -0.267 | [-0.667, +0.067] |  |
| learned - raw | RMS jerk | -78.729 | [-96.094, -62.069] | ✓ |
| reduced - raw | tracking NRMSE | -0.030 | [-0.051, -0.009] | ✓ |
| reduced - raw | correct direction % | -1.954 | [-5.144, +1.558] |  |
| reduced - raw | direction precision | -0.044 | [-0.147, +0.035] |  |
| reduced - raw | moving during cue % | -5.794 | [-10.580, -0.671] | ✗ |
| reduced - raw | wrong direction % | -3.840 | [-7.240, -0.511] | ✓ |
| reduced - raw | latency s | +0.451 | [+0.357, +0.528] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.533, +0.033] |  |
| reduced - raw | RMS jerk | -75.324 | [-92.003, -58.869] | ✓ |

One subject (S001), two held-out runs, simulation only.
