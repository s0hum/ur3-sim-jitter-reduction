# Fair comparison and trial-level statistics - S086 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.938 | 137.3 | -2.64 | 21.3 | 0.34 | 62.6 | 41.3 | 9.8 | 25.0 | 1.44 |
| Butterworth, Phase 5 params | 0.890 | 1.8 | -2.19 | 17.5 | 0.35 | 50.6 | 33.1 | 10.3 | 17.7 | 1.89 |
| Butterworth, re-tuned on the same sim logs | 0.904 | 3.1 | -2.31 | 18.2 | 0.34 | 54.9 | 36.7 | 13.1 | 22.7 | 1.75 |
| learned, command history only | 0.833 | 0.5 | -1.85 | 16.5 | 0.35 | 45.7 | 29.2 | 7.9 | 11.0 | 2.61 |
| learned, decoder probs only | 0.942 | 0.4 | -2.10 | 27.9 | 0.36 | 75.9 | 48.0 | 9.3 | 12.2 | 1.81 |
| learned, probs + command (deployed) | 0.916 | 0.5 | -2.11 | 30.1 | 0.37 | 77.4 | 47.3 | 8.4 | 12.4 | 1.07 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.048 | [-0.152, +0.048] |  |
| learned - reduced | correct direction % | +6.939 | [-1.465, +15.635] |  |
| learned - reduced | direction precision | +0.031 | [-0.093, +0.158] |  |
| learned - reduced | moving during cue % | +13.497 | [+2.832, +23.428] | ✓ |
| learned - reduced | wrong direction % | +6.558 | [-4.225, +17.584] |  |
| learned - reduced | latency s | -0.541 | [-1.109, +0.029] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.600, +0.100] |  |
| learned - reduced | RMS jerk | -7.366 | [-18.332, +4.161] |  |
| learned - raw | tracking NRMSE | -0.088 | [-0.195, +0.013] |  |
| learned - raw | correct direction % | +2.958 | [-5.707, +11.613] |  |
| learned - raw | direction precision | +0.038 | [-0.079, +0.156] |  |
| learned - raw | moving during cue % | +1.257 | [-10.283, +12.329] |  |
| learned - raw | wrong direction % | -1.701 | [-12.978, +9.950] |  |
| learned - raw | latency s | -0.104 | [-0.671, +0.444] |  |
| learned - raw | false starts / trial | -0.133 | [-0.500, +0.200] |  |
| learned - raw | RMS jerk | -107.662 | [-120.669, -93.749] | ✓ |
| reduced - raw | tracking NRMSE | -0.039 | [-0.051, -0.027] | ✓ |
| reduced - raw | correct direction % | -3.980 | [-5.503, -2.483] | ✗ |
| reduced - raw | direction precision | +0.010 | [-0.010, +0.029] |  |
| reduced - raw | moving during cue % | -12.240 | [-14.752, -9.727] | ✗ |
| reduced - raw | wrong direction % | -8.260 | [-10.444, -6.207] | ✓ |
| reduced - raw | latency s | +0.368 | [+0.321, +0.420] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.133, +0.333] |  |
| reduced - raw | RMS jerk | -100.296 | [-114.944, -85.840] | ✓ |

One subject (S086), two held-out runs, simulation only.
