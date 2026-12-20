# Fair comparison and trial-level statistics - S108 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.927 | 117.8 | -2.63 | 10.1 | 0.21 | 48.0 | 37.9 | 8.8 | 16.7 | 2.25 |
| Butterworth, Phase 5 params | 0.886 | 1.6 | -2.04 | 8.7 | 0.22 | 39.7 | 31.0 | 10.7 | 13.6 | 2.66 |
| Butterworth, re-tuned on the same sim logs | 0.886 | 1.6 | -2.04 | 8.7 | 0.22 | 39.7 | 31.0 | 10.7 | 13.6 | 2.66 |
| learned, command history only | 0.770 | 0.2 | -1.71 | 2.2 | 0.20 | 10.9 | 8.8 | 1.5 | 1.5 | 2.97 |
| learned, decoder probs only | 0.802 | 0.2 | -1.61 | 6.3 | 0.26 | 25.7 | 19.4 | 1.5 | 3.6 | 2.96 |
| learned, probs + command (deployed) | 0.804 | 0.3 | -1.70 | 9.7 | 0.30 | 32.3 | 22.6 | 1.5 | 5.1 | 2.82 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.070 | [-0.147, +0.004] |  |
| learned - reduced | correct direction % | -2.515 | [-10.453, +6.052] |  |
| learned - reduced | direction precision | +0.046 | [-0.121, +0.215] |  |
| learned - reduced | moving during cue % | -8.263 | [-21.018, +4.818] |  |
| learned - reduced | wrong direction % | -5.748 | [-16.578, +5.226] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.600, -0.200] | ✓ |
| learned - reduced | RMS jerk | -9.073 | [-15.853, -2.329] | ✓ |
| learned - raw | tracking NRMSE | -0.118 | [-0.205, -0.036] | ✓ |
| learned - raw | correct direction % | -3.514 | [-12.386, +5.821] |  |
| learned - raw | direction precision | +0.097 | [-0.081, +0.286] |  |
| learned - raw | moving during cue % | -18.006 | [-31.113, -4.299] | ✗ |
| learned - raw | wrong direction % | -14.493 | [-26.981, -2.075] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.467 | [-0.733, -0.200] | ✓ |
| learned - raw | RMS jerk | -96.993 | [-111.440, -80.826] | ✓ |
| reduced - raw | tracking NRMSE | -0.048 | [-0.074, -0.024] | ✓ |
| reduced - raw | correct direction % | -0.999 | [-2.729, +0.654] |  |
| reduced - raw | direction precision | +0.013 | [+0.000, +0.030] | ✓ |
| reduced - raw | moving during cue % | -9.744 | [-15.594, -3.417] | ✗ |
| reduced - raw | wrong direction % | -8.745 | [-14.516, -2.643] | ✓ |
| reduced - raw | latency s | +0.487 | [+0.247, +0.825] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.267, +0.167] |  |
| reduced - raw | RMS jerk | -87.920 | [-102.988, -71.747] | ✓ |

One subject (S108), two held-out runs, simulation only.
