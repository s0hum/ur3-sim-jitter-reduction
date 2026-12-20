# Fair comparison and trial-level statistics - S012 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.942 | 113.4 | -2.60 | 19.8 | 0.43 | 49.8 | 30.1 | 3.9 | 16.7 | 1.37 |
| Butterworth, Phase 5 params | 0.908 | 1.5 | -2.15 | 18.1 | 0.43 | 45.1 | 27.0 | 15.6 | 14.1 | 1.71 |
| Butterworth, re-tuned on the same sim logs | 0.910 | 1.5 | -2.14 | 17.9 | 0.43 | 44.6 | 26.7 | 15.6 | 14.1 | 1.79 |
| learned, command history only | 0.741 | 0.1 | -2.28 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.792 | 0.2 | -2.13 | 11.4 | 0.55 | 27.0 | 15.6 | 3.4 | 3.6 | 1.98 |
| learned, probs + command (deployed) | 0.810 | 0.2 | -2.06 | 19.2 | 0.43 | 44.4 | 25.3 | 3.4 | 4.6 | 1.49 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.148 | [-0.214, -0.069] | ✓ |
| learned - reduced | correct direction % | -13.709 | [-21.281, -6.446] | ✗ |
| learned - reduced | direction precision | +0.047 | [-0.140, +0.232] |  |
| learned - reduced | moving during cue % | -23.219 | [-30.974, -15.451] | ✗ |
| learned - reduced | wrong direction % | -9.510 | [-17.504, -0.526] | ✓ |
| learned - reduced | latency s | +0.633 | [+0.040, +1.280] | ✗ |
| learned - reduced | false starts / trial | -0.700 | [-0.967, -0.433] | ✓ |
| learned - reduced | RMS jerk | -10.584 | [-19.144, -1.642] | ✓ |
| learned - raw | tracking NRMSE | -0.177 | [-0.239, -0.102] | ✓ |
| learned - raw | correct direction % | -16.779 | [-25.191, -8.914] | ✗ |
| learned - raw | direction precision | +0.020 | [-0.148, +0.170] |  |
| learned - raw | moving during cue % | -30.850 | [-40.128, -21.198] | ✗ |
| learned - raw | wrong direction % | -14.071 | [-22.439, -4.597] | ✓ |
| learned - raw | latency s | +0.845 | [+0.520, +1.170] | ✗ |
| learned - raw | false starts / trial | +0.000 | [-0.200, +0.200] |  |
| learned - raw | RMS jerk | -81.427 | [-98.191, -65.058] | ✓ |
| reduced - raw | tracking NRMSE | -0.028 | [-0.047, -0.010] | ✓ |
| reduced - raw | correct direction % | -3.070 | [-6.040, +0.021] |  |
| reduced - raw | direction precision | -0.007 | [-0.043, +0.026] |  |
| reduced - raw | moving during cue % | -7.632 | [-10.777, -4.185] | ✗ |
| reduced - raw | wrong direction % | -4.561 | [-6.985, -2.106] | ✓ |
| reduced - raw | latency s | +0.354 | [+0.214, +0.482] | ✗ |
| reduced - raw | false starts / trial | +0.700 | [+0.433, +1.000] | ✗ |
| reduced - raw | RMS jerk | -70.843 | [-86.519, -55.315] | ✓ |

One subject (S012), two held-out runs, simulation only.
