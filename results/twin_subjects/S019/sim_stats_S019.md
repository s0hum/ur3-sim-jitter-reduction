# Fair comparison and trial-level statistics - S019 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 124.2 | -2.97 | 48.1 | 0.67 | 71.6 | 23.5 | 11.2 | 23.8 | 1.25 |
| Butterworth, Phase 5 params | 0.743 | 1.6 | -2.30 | 43.9 | 0.68 | 64.2 | 20.2 | 10.7 | 17.9 | 1.63 |
| Butterworth, re-tuned on the same sim logs | 0.733 | 0.4 | -1.99 | 37.2 | 0.66 | 55.6 | 18.4 | 8.3 | 13.3 | 2.08 |
| learned, command history only | 0.682 | 0.2 | -1.92 | 20.7 | 0.79 | 26.3 | 5.6 | 3.4 | 6.1 | 2.27 |
| learned, decoder probs only | 0.578 | 0.1 | -1.90 | 53.8 | 0.91 | 58.2 | 4.4 | 4.4 | 6.5 | 1.22 |
| learned, probs + command (deployed) | 0.581 | 0.2 | -1.95 | 48.4 | 0.92 | 51.7 | 3.3 | 6.3 | 6.5 | 1.16 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.183 | [-0.232, -0.131] | ✓ |
| learned - reduced | correct direction % | +11.967 | [+3.980, +19.626] | ✓ |
| learned - reduced | direction precision | +0.283 | [+0.163, +0.416] | ✓ |
| learned - reduced | moving during cue % | -2.501 | [-11.481, +6.264] |  |
| learned - reduced | wrong direction % | -14.468 | [-19.657, -9.735] | ✓ |
| learned - reduced | latency s | -0.449 | [-0.905, -0.052] | ✓ |
| learned - reduced | false starts / trial | -0.267 | [-0.533, -0.033] | ✓ |
| learned - reduced | RMS jerk | -12.036 | [-18.753, -6.086] | ✓ |
| learned - raw | tracking NRMSE | -0.197 | [-0.254, -0.135] | ✓ |
| learned - raw | correct direction % | +0.990 | [-7.326, +8.702] |  |
| learned - raw | direction precision | +0.233 | [+0.127, +0.343] | ✓ |
| learned - raw | moving during cue % | -18.926 | [-27.614, -10.398] | ✗ |
| learned - raw | wrong direction % | -19.916 | [-25.645, -14.450] | ✓ |
| learned - raw | latency s | +0.133 | [-0.233, +0.458] |  |
| learned - raw | false starts / trial | -0.367 | [-0.700, -0.067] | ✓ |
| learned - raw | RMS jerk | -111.011 | [-122.584, -99.611] | ✓ |
| reduced - raw | tracking NRMSE | -0.014 | [-0.042, +0.017] |  |
| reduced - raw | correct direction % | -10.977 | [-14.085, -7.786] | ✗ |
| reduced - raw | direction precision | -0.038 | [-0.106, +0.027] |  |
| reduced - raw | moving during cue % | -16.425 | [-21.112, -11.761] | ✗ |
| reduced - raw | wrong direction % | -5.448 | [-9.114, -1.806] | ✓ |
| reduced - raw | latency s | +0.542 | [+0.418, +0.672] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.367, +0.167] |  |
| reduced - raw | RMS jerk | -98.976 | [-111.090, -87.501] | ✓ |

One subject (S019), two held-out runs, simulation only.
