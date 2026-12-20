# Fair comparison and trial-level statistics - S069 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.998 | 126.6 | -2.63 | 17.5 | 0.33 | 51.8 | 34.4 | 9.8 | 22.5 | 2.25 |
| Butterworth, Phase 5 params | 0.977 | 2.8 | -2.57 | 14.4 | 0.31 | 46.2 | 31.7 | 16.6 | 18.9 | 2.44 |
| Butterworth, re-tuned on the same sim logs | 0.974 | 2.8 | -2.50 | 14.9 | 0.31 | 46.7 | 31.8 | 16.6 | 18.9 | 2.34 |
| learned, command history only | 0.839 | 3.1 | -2.09 | 11.7 | 0.32 | 36.6 | 24.9 | 21.0 | 19.9 | 2.08 |
| learned, decoder probs only | 1.087 | 2.4 | -2.36 | 26.4 | 0.30 | 85.4 | 59.0 | 13.2 | 13.6 | 1.68 |
| learned, probs + command (deployed) | 1.081 | 2.7 | -2.39 | 26.2 | 0.30 | 85.3 | 59.1 | 12.7 | 16.0 | 1.44 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.146 | [-0.248, -0.047] | ✓ |
| learned - reduced | correct direction % | +9.104 | [-5.862, +24.135] |  |
| learned - reduced | direction precision | +0.218 | [-0.020, +0.445] |  |
| learned - reduced | moving during cue % | +5.347 | [-9.526, +19.013] |  |
| learned - reduced | wrong direction % | -3.757 | [-15.284, +8.217] |  |
| learned - reduced | latency s | -0.252 | [-1.812, +1.524] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.700, +0.100] |  |
| learned - reduced | RMS jerk | -4.934 | [-13.640, +3.633] |  |
| learned - raw | tracking NRMSE | -0.158 | [-0.254, -0.062] | ✓ |
| learned - raw | correct direction % | +5.750 | [-9.209, +20.630] |  |
| learned - raw | direction precision | +0.122 | [-0.115, +0.353] |  |
| learned - raw | moving during cue % | -0.916 | [-15.552, +12.556] |  |
| learned - raw | wrong direction % | -6.666 | [-18.205, +5.427] |  |
| learned - raw | latency s | -0.650 | [-1.252, +0.028] |  |
| learned - raw | false starts / trial | +0.000 | [-0.267, +0.267] |  |
| learned - raw | RMS jerk | -93.646 | [-109.631, -75.790] | ✓ |
| reduced - raw | tracking NRMSE | -0.012 | [-0.039, +0.014] |  |
| reduced - raw | correct direction % | -3.354 | [-5.849, -0.763] | ✗ |
| reduced - raw | direction precision | -0.043 | [-0.125, +0.036] |  |
| reduced - raw | moving during cue % | -6.263 | [-10.081, -2.435] | ✗ |
| reduced - raw | wrong direction % | -2.908 | [-6.658, +0.850] |  |
| reduced - raw | latency s | +0.066 | [-0.430, +0.441] |  |
| reduced - raw | false starts / trial | +0.300 | [+0.067, +0.567] | ✗ |
| reduced - raw | RMS jerk | -88.712 | [-102.573, -74.524] | ✓ |

One subject (S069), two held-out runs, simulation only.
