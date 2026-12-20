# Fair comparison and trial-level statistics - S017 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.931 | 138.0 | -2.77 | 10.8 | 0.19 | 46.3 | 35.4 | 7.8 | 25.0 | 1.93 |
| Butterworth, Phase 5 params | 0.876 | 1.8 | -2.16 | 7.4 | 0.17 | 35.7 | 28.3 | 9.3 | 14.3 | 2.33 |
| Butterworth, re-tuned on the same sim logs | 0.897 | 1.4 | -2.03 | 8.2 | 0.18 | 35.3 | 27.2 | 8.8 | 13.6 | 2.60 |
| learned, command history only | 1.115 | 8.0 | -2.74 | 23.7 | 0.28 | 85.3 | 61.7 | 20.0 | 23.8 | 1.19 |
| learned, decoder probs only | 0.850 | 4.5 | -2.22 | 11.5 | 0.25 | 41.2 | 29.7 | 3.4 | 6.5 | 1.55 |
| learned, probs + command (deployed) | 0.881 | 5.8 | -2.42 | 12.8 | 0.28 | 44.1 | 31.3 | 3.9 | 9.7 | 2.12 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.056 | [-0.132, +0.019] |  |
| learned - reduced | correct direction % | -0.807 | [-6.894, +6.162] |  |
| learned - reduced | direction precision | -0.005 | [-0.196, +0.193] |  |
| learned - reduced | moving during cue % | -0.227 | [-13.281, +12.528] |  |
| learned - reduced | wrong direction % | +0.580 | [-11.827, +12.995] |  |
| learned - reduced | latency s | -0.150 | [-1.215, +1.415] |  |
| learned - reduced | false starts / trial | -0.500 | [-0.833, -0.167] | ✓ |
| learned - reduced | RMS jerk | +1.026 | [-8.249, +10.595] |  |
| learned - raw | tracking NRMSE | -0.099 | [-0.177, -0.023] | ✓ |
| learned - raw | correct direction % | -3.457 | [-9.444, +2.998] |  |
| learned - raw | direction precision | +0.045 | [-0.094, +0.203] |  |
| learned - raw | moving during cue % | -13.312 | [-26.664, -0.343] | ✗ |
| learned - raw | wrong direction % | -9.855 | [-22.139, +2.041] |  |
| learned - raw | latency s | -0.507 | [-1.363, +0.157] |  |
| learned - raw | false starts / trial | -0.267 | [-0.533, +0.000] |  |
| learned - raw | RMS jerk | -103.610 | [-125.464, -80.635] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.076, -0.011] | ✓ |
| reduced - raw | correct direction % | -2.649 | [-5.289, -0.316] | ✗ |
| reduced - raw | direction precision | +0.041 | [-0.036, +0.125] |  |
| reduced - raw | moving during cue % | -13.085 | [-18.003, -7.794] | ✗ |
| reduced - raw | wrong direction % | -10.436 | [-15.606, -5.046] | ✓ |
| reduced - raw | latency s | +0.460 | [-0.202, +0.976] |  |
| reduced - raw | false starts / trial | +0.233 | [-0.033, +0.500] |  |
| reduced - raw | RMS jerk | -104.636 | [-127.031, -83.627] | ✓ |

One subject (S017), two held-out runs, simulation only.
