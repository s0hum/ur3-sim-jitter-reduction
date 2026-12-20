# Fair comparison and trial-level statistics - S013 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.028 | 149.3 | -3.00 | 18.6 | 0.32 | 57.0 | 38.4 | 9.8 | 27.4 | 1.38 |
| Butterworth, Phase 5 params | 0.989 | 2.4 | -2.27 | 17.3 | 0.33 | 50.8 | 33.5 | 14.6 | 15.8 | 1.45 |
| Butterworth, re-tuned on the same sim logs | 0.979 | 3.4 | -2.75 | 16.2 | 0.32 | 49.1 | 32.9 | 22.0 | 19.1 | 1.31 |
| learned, command history only | 0.711 | 0.1 | -1.53 | 0.2 | 1.00 | 0.2 | 0.0 | 0.5 | 0.0 | 4.02 |
| learned, decoder probs only | 0.804 | 0.5 | -1.85 | 9.6 | 0.34 | 28.2 | 18.6 | 3.9 | 2.2 | 1.85 |
| learned, probs + command (deployed) | 0.810 | 0.6 | -1.91 | 10.0 | 0.29 | 28.9 | 19.0 | 6.3 | 2.7 | 0.24 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.211 | [-0.323, -0.103] | ✓ |
| learned - reduced | correct direction % | -11.395 | [-23.138, +0.052] |  |
| learned - reduced | direction precision | +0.045 | [-0.286, +0.362] |  |
| learned - reduced | moving during cue % | -33.498 | [-46.906, -19.939] | ✗ |
| learned - reduced | wrong direction % | -22.103 | [-35.086, -9.477] | ✓ |
| learned - reduced | latency s | +0.064 | [-1.272, +1.576] |  |
| learned - reduced | false starts / trial | -0.767 | [-1.100, -0.433] | ✓ |
| learned - reduced | RMS jerk | -18.983 | [-27.971, -9.680] | ✓ |
| learned - raw | tracking NRMSE | -0.260 | [-0.366, -0.155] | ✓ |
| learned - raw | correct direction % | -11.866 | [-23.384, -0.595] | ✗ |
| learned - raw | direction precision | +0.065 | [-0.251, +0.363] |  |
| learned - raw | moving during cue % | -41.836 | [-55.430, -28.038] | ✗ |
| learned - raw | wrong direction % | -29.969 | [-44.206, -15.857] | ✓ |
| learned - raw | latency s | +0.143 | [-1.100, +1.533] |  |
| learned - raw | false starts / trial | -0.433 | [-0.733, -0.167] | ✓ |
| learned - raw | RMS jerk | -123.012 | [-142.330, -102.984] | ✓ |
| reduced - raw | tracking NRMSE | -0.049 | [-0.073, -0.025] | ✓ |
| reduced - raw | correct direction % | -0.471 | [-3.568, +2.892] |  |
| reduced - raw | direction precision | +0.014 | [-0.047, +0.076] |  |
| reduced - raw | moving during cue % | -8.338 | [-13.461, -3.116] | ✗ |
| reduced - raw | wrong direction % | -7.867 | [-11.923, -3.930] | ✓ |
| reduced - raw | latency s | +0.220 | [-0.215, +0.523] |  |
| reduced - raw | false starts / trial | +0.333 | [-0.033, +0.700] |  |
| reduced - raw | RMS jerk | -104.029 | [-124.598, -83.348] | ✓ |

One subject (S013), two held-out runs, simulation only.
