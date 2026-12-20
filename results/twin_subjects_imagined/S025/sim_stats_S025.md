# Fair comparison and trial-level statistics - S025 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.945 | 127.8 | -2.90 | 19.5 | 0.38 | 59.1 | 39.6 | 10.2 | 20.1 | 2.00 |
| Butterworth, Phase 5 params | 0.888 | 1.7 | -2.34 | 18.7 | 0.40 | 51.6 | 32.9 | 14.1 | 14.3 | 0.28 |
| Butterworth, re-tuned on the same sim logs | 0.812 | 0.5 | -2.00 | 18.2 | 0.45 | 42.7 | 24.5 | 11.2 | 11.4 | 0.30 |
| learned, command history only | 0.839 | 0.4 | -2.07 | 24.2 | 0.46 | 53.1 | 28.9 | 10.7 | 10.9 | 0.50 |
| learned, decoder probs only | 0.930 | 0.5 | -2.13 | 27.5 | 0.43 | 67.2 | 39.7 | 9.3 | 10.4 | 0.24 |
| learned, probs + command (deployed) | 0.928 | 0.5 | -2.26 | 29.2 | 0.43 | 68.7 | 39.5 | 11.2 | 10.9 | 0.24 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.001 | [-0.051, +0.063] |  |
| learned - reduced | correct direction % | -1.531 | [-7.896, +4.921] |  |
| learned - reduced | direction precision | -0.001 | [-0.042, +0.035] |  |
| learned - reduced | moving during cue % | +0.466 | [-9.878, +11.770] |  |
| learned - reduced | wrong direction % | +1.997 | [-5.735, +11.680] |  |
| learned - reduced | latency s | +0.398 | [-0.132, +0.907] |  |
| learned - reduced | false starts / trial | -0.167 | [-0.533, +0.167] |  |
| learned - reduced | RMS jerk | +0.582 | [-8.013, +9.098] |  |
| learned - raw | tracking NRMSE | -0.075 | [-0.129, -0.014] | ✓ |
| learned - raw | correct direction % | -2.674 | [-9.025, +4.108] |  |
| learned - raw | direction precision | +0.000 | [-0.048, +0.048] |  |
| learned - raw | moving during cue % | -12.387 | [-23.844, +0.031] |  |
| learned - raw | wrong direction % | -9.713 | [-18.539, +0.412] |  |
| learned - raw | latency s | +0.735 | [+0.111, +1.349] | ✗ |
| learned - raw | false starts / trial | +0.100 | [-0.167, +0.367] |  |
| learned - raw | RMS jerk | -85.180 | [-103.014, -67.417] | ✓ |
| reduced - raw | tracking NRMSE | -0.076 | [-0.097, -0.057] | ✓ |
| reduced - raw | correct direction % | -1.143 | [-3.709, +1.441] |  |
| reduced - raw | direction precision | +0.013 | [-0.005, +0.032] |  |
| reduced - raw | moving during cue % | -12.853 | [-18.702, -7.137] | ✗ |
| reduced - raw | wrong direction % | -11.710 | [-16.526, -7.160] | ✓ |
| reduced - raw | latency s | +0.320 | [+0.128, +0.571] | ✗ |
| reduced - raw | false starts / trial | +0.267 | [-0.067, +0.633] |  |
| reduced - raw | RMS jerk | -85.762 | [-102.344, -69.186] | ✓ |

One subject (S025), two held-out runs, simulation only.
