# Fair comparison and trial-level statistics - S078 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 146.7 | -2.92 | 18.6 | 0.30 | 65.2 | 46.6 | 13.2 | 31.0 | 1.06 |
| Butterworth, Phase 5 params | 0.977 | 1.9 | -2.92 | 17.0 | 0.31 | 56.8 | 39.8 | 16.6 | 21.1 | 1.47 |
| Butterworth, re-tuned on the same sim logs | 0.966 | 1.0 | -2.41 | 17.4 | 0.32 | 55.8 | 38.3 | 13.2 | 18.9 | 1.28 |
| learned, command history only | 0.954 | 1.2 | -2.35 | 8.5 | 0.16 | 50.9 | 42.4 | 18.5 | 22.8 | 2.55 |
| learned, decoder probs only | 1.050 | 1.2 | -2.41 | 23.5 | 0.31 | 76.3 | 52.8 | 16.6 | 18.4 | 0.95 |
| learned, probs + command (deployed) | 0.886 | 0.9 | -2.31 | 16.0 | 0.36 | 43.6 | 27.6 | 11.2 | 10.2 | 1.25 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.099 | [-0.180, -0.011] | ✓ |
| learned - reduced | correct direction % | -7.906 | [-17.490, +0.937] |  |
| learned - reduced | direction precision | -0.038 | [-0.245, +0.175] |  |
| learned - reduced | moving during cue % | -23.117 | [-37.118, -8.617] | ✗ |
| learned - reduced | wrong direction % | -15.211 | [-28.885, -1.448] | ✓ |
| learned - reduced | latency s | +0.084 | [-1.576, +1.848] |  |
| learned - reduced | false starts / trial | -0.367 | [-0.700, -0.033] | ✓ |
| learned - reduced | RMS jerk | -18.825 | [-27.813, -9.561] | ✓ |
| learned - raw | tracking NRMSE | -0.153 | [-0.239, -0.067] | ✓ |
| learned - raw | correct direction % | -9.792 | [-18.789, -1.211] | ✗ |
| learned - raw | direction precision | -0.095 | [-0.276, +0.091] |  |
| learned - raw | moving during cue % | -33.799 | [-47.131, -20.292] | ✗ |
| learned - raw | wrong direction % | -24.007 | [-37.996, -9.867] | ✓ |
| learned - raw | latency s | +0.226 | [-0.806, +1.349] |  |
| learned - raw | false starts / trial | -0.233 | [-0.567, +0.100] |  |
| learned - raw | RMS jerk | -116.827 | [-133.991, -100.075] | ✓ |
| reduced - raw | tracking NRMSE | -0.054 | [-0.103, -0.007] | ✓ |
| reduced - raw | correct direction % | -1.886 | [-5.825, +2.033] |  |
| reduced - raw | direction precision | +0.007 | [-0.060, +0.062] |  |
| reduced - raw | moving during cue % | -10.682 | [-17.695, -3.941] | ✗ |
| reduced - raw | wrong direction % | -8.796 | [-15.943, -2.049] | ✓ |
| reduced - raw | latency s | +0.402 | [-0.288, +0.940] |  |
| reduced - raw | false starts / trial | +0.133 | [-0.133, +0.400] |  |
| reduced - raw | RMS jerk | -98.003 | [-115.012, -80.988] | ✓ |

One subject (S078), two held-out runs, simulation only.
