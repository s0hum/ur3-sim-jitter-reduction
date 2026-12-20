# Fair comparison and trial-level statistics - S015 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.923 | 112.1 | -2.76 | 17.9 | 0.44 | 53.2 | 35.4 | 5.9 | 16.0 | 1.38 |
| Butterworth, Phase 5 params | 0.885 | 1.4 | -2.42 | 17.0 | 0.47 | 48.1 | 31.1 | 11.7 | 11.4 | 1.10 |
| Butterworth, re-tuned on the same sim logs | 0.886 | 1.2 | -2.17 | 18.0 | 0.49 | 48.2 | 30.2 | 11.2 | 11.2 | 1.35 |
| learned, command history only | 0.839 | 0.3 | -2.15 | 20.7 | 0.47 | 53.6 | 32.9 | 9.3 | 9.0 | 1.40 |
| learned, decoder probs only | 0.919 | 0.3 | -2.31 | 30.3 | 0.45 | 72.0 | 41.7 | 10.7 | 9.7 | 1.26 |
| learned, probs + command (deployed) | 0.917 | 0.4 | -2.28 | 29.6 | 0.45 | 71.0 | 41.4 | 10.2 | 9.7 | 1.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.061 | [-0.109, -0.015] | ✓ |
| learned - reduced | correct direction % | +6.914 | [+1.189, +13.583] | ✓ |
| learned - reduced | direction precision | +0.019 | [+0.000, +0.056] |  |
| learned - reduced | moving during cue % | +11.586 | [+2.393, +20.676] | ✓ |
| learned - reduced | wrong direction % | +4.671 | [-2.788, +12.326] |  |
| learned - reduced | latency s | +0.202 | [-0.050, +0.487] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.200, +0.233] |  |
| learned - reduced | RMS jerk | -4.985 | [-15.230, +5.274] |  |
| learned - raw | tracking NRMSE | -0.086 | [-0.142, -0.035] | ✓ |
| learned - raw | correct direction % | +5.187 | [-2.183, +13.418] |  |
| learned - raw | direction precision | +0.052 | [+0.003, +0.114] | ✓ |
| learned - raw | moving during cue % | +3.731 | [-7.757, +14.949] |  |
| learned - raw | wrong direction % | -1.457 | [-10.057, +6.592] |  |
| learned - raw | latency s | +0.225 | [-0.648, +0.908] |  |
| learned - raw | false starts / trial | +0.300 | [+0.067, +0.533] | ✗ |
| learned - raw | RMS jerk | -76.092 | [-96.040, -55.382] | ✓ |
| reduced - raw | tracking NRMSE | -0.025 | [-0.044, -0.007] | ✓ |
| reduced - raw | correct direction % | -1.727 | [-4.818, +1.363] |  |
| reduced - raw | direction precision | +0.015 | [+0.000, +0.038] |  |
| reduced - raw | moving during cue % | -7.855 | [-13.164, -2.621] | ✗ |
| reduced - raw | wrong direction % | -6.128 | [-10.017, -2.395] | ✓ |
| reduced - raw | latency s | +0.309 | [-0.305, +0.771] |  |
| reduced - raw | false starts / trial | +0.300 | [+0.033, +0.567] | ✗ |
| reduced - raw | RMS jerk | -71.106 | [-88.240, -53.120] | ✓ |

One subject (S015), two held-out runs, simulation only.
