# Fair comparison and trial-level statistics - S107 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 127.7 | -2.93 | 17.2 | 0.28 | 59.5 | 42.4 | 10.3 | 21.5 | 1.37 |
| Butterworth, Phase 5 params | 0.932 | 1.0 | -2.46 | 15.4 | 0.29 | 52.5 | 37.0 | 12.6 | 15.5 | 1.45 |
| Butterworth, re-tuned on the same sim logs | 0.902 | 0.4 | -2.42 | 17.0 | 0.32 | 53.7 | 36.7 | 14.9 | 11.9 | 0.78 |
| learned, command history only | 1.132 | 1.1 | -2.44 | 19.8 | 0.23 | 85.3 | 65.5 | 11.7 | 20.5 | 0.69 |
| learned, decoder probs only | 1.018 | 0.9 | -2.68 | 21.4 | 0.30 | 72.0 | 50.6 | 13.5 | 15.3 | 0.17 |
| learned, probs + command (deployed) | 1.039 | 1.0 | -2.58 | 18.4 | 0.27 | 69.1 | 50.7 | 14.5 | 17.2 | 0.43 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.030 | [-0.073, +0.137] |  |
| learned - reduced | correct direction % | +7.817 | [-3.790, +18.719] |  |
| learned - reduced | direction precision | +0.034 | [-0.237, +0.299] |  |
| learned - reduced | moving during cue % | +18.498 | [+0.836, +35.251] | ✓ |
| learned - reduced | wrong direction % | +10.681 | [-6.450, +27.840] |  |
| learned - reduced | latency s | -0.943 | [-1.870, -0.010] | ✓ |
| learned - reduced | false starts / trial | +0.367 | [+0.033, +0.700] | ✗ |
| learned - reduced | RMS jerk | +2.402 | [-5.925, +10.465] |  |
| learned - raw | tracking NRMSE | -0.071 | [-0.173, +0.036] |  |
| learned - raw | correct direction % | +2.152 | [-8.480, +13.236] |  |
| learned - raw | direction precision | +0.073 | [-0.108, +0.259] |  |
| learned - raw | moving during cue % | -4.489 | [-22.383, +13.306] |  |
| learned - raw | wrong direction % | -6.641 | [-23.338, +10.587] |  |
| learned - raw | latency s | +0.185 | [-0.060, +0.425] |  |
| learned - raw | false starts / trial | +0.233 | [-0.067, +0.500] |  |
| learned - raw | RMS jerk | -94.611 | [-111.678, -76.252] | ✓ |
| reduced - raw | tracking NRMSE | -0.101 | [-0.151, -0.047] | ✓ |
| reduced - raw | correct direction % | -5.665 | [-13.664, +2.848] |  |
| reduced - raw | direction precision | -0.056 | [-0.191, +0.088] |  |
| reduced - raw | moving during cue % | -22.987 | [-36.572, -9.453] | ✗ |
| reduced - raw | wrong direction % | -17.322 | [-28.652, -6.116] | ✓ |
| reduced - raw | latency s | +1.383 | [+0.727, +1.960] | ✗ |
| reduced - raw | false starts / trial | -0.133 | [-0.533, +0.267] |  |
| reduced - raw | RMS jerk | -97.013 | [-112.672, -80.270] | ✓ |

One subject (S107), two held-out runs, simulation only.
