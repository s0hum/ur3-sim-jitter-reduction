# Fair comparison and trial-level statistics - S041 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.900 | 125.9 | -2.81 | 32.6 | 0.50 | 65.1 | 32.5 | 15.1 | 23.0 | 1.25 |
| Butterworth, Phase 5 params | 0.840 | 1.0 | -2.12 | 29.1 | 0.50 | 55.7 | 26.6 | 10.7 | 14.3 | 1.77 |
| Butterworth, re-tuned on the same sim logs | 0.826 | 0.4 | -2.12 | 25.8 | 0.47 | 51.3 | 25.4 | 10.2 | 11.9 | 2.10 |
| learned, command history only | 0.742 | 0.2 | -1.60 | 13.3 | 0.44 | 25.9 | 12.6 | 2.4 | 4.8 | 2.51 |
| learned, decoder probs only | 0.788 | 0.3 | -1.79 | 27.6 | 0.49 | 48.5 | 20.9 | 5.4 | 5.3 | 1.41 |
| learned, probs + command (deployed) | 0.803 | 0.3 | -1.91 | 29.6 | 0.48 | 54.0 | 24.3 | 6.3 | 4.6 | 1.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.059 | [-0.140, +0.018] |  |
| learned - reduced | correct direction % | -2.736 | [-10.463, +5.523] |  |
| learned - reduced | direction precision | +0.021 | [-0.122, +0.170] |  |
| learned - reduced | moving during cue % | -8.830 | [-20.844, +3.559] |  |
| learned - reduced | wrong direction % | -6.094 | [-17.624, +5.390] |  |
| learned - reduced | latency s | +0.390 | [-0.390, +1.292] |  |
| learned - reduced | false starts / trial | -0.467 | [-0.767, -0.200] | ✓ |
| learned - reduced | RMS jerk | -5.418 | [-13.939, +3.103] |  |
| learned - raw | tracking NRMSE | -0.147 | [-0.246, -0.049] | ✓ |
| learned - raw | correct direction % | -9.221 | [-18.315, +0.350] |  |
| learned - raw | direction precision | +0.007 | [-0.164, +0.172] |  |
| learned - raw | moving during cue % | -25.545 | [-39.713, -11.307] | ✗ |
| learned - raw | wrong direction % | -16.324 | [-30.116, -2.200] | ✓ |
| learned - raw | latency s | +0.850 | [+0.142, +1.670] | ✗ |
| learned - raw | false starts / trial | -0.633 | [-1.167, -0.166] | ✓ |
| learned - raw | RMS jerk | -97.104 | [-110.570, -83.973] | ✓ |
| reduced - raw | tracking NRMSE | -0.088 | [-0.132, -0.045] | ✓ |
| reduced - raw | correct direction % | -6.485 | [-9.951, -3.264] | ✗ |
| reduced - raw | direction precision | -0.038 | [-0.131, +0.037] |  |
| reduced - raw | moving during cue % | -16.715 | [-23.503, -10.216] | ✗ |
| reduced - raw | wrong direction % | -10.230 | [-16.245, -4.498] | ✓ |
| reduced - raw | latency s | +0.545 | [+0.395, +0.696] | ✗ |
| reduced - raw | false starts / trial | -0.167 | [-0.667, +0.300] |  |
| reduced - raw | RMS jerk | -91.686 | [-108.188, -75.596] | ✓ |

One subject (S041), two held-out runs, simulation only.
