# Fair comparison and trial-level statistics - S058 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.934 | 132.9 | -2.63 | 17.8 | 0.32 | 55.4 | 37.6 | 11.7 | 20.1 | 0.76 |
| Butterworth, Phase 5 params | 0.879 | 1.7 | -2.19 | 16.1 | 0.34 | 44.9 | 28.8 | 14.1 | 14.8 | 0.96 |
| Butterworth, re-tuned on the same sim logs | 0.894 | 3.0 | -2.29 | 16.5 | 0.33 | 47.7 | 31.2 | 16.1 | 14.8 | 0.87 |
| learned, command history only | 0.802 | 0.4 | -1.95 | 5.9 | 0.29 | 26.1 | 20.1 | 6.8 | 5.1 | 2.11 |
| learned, decoder probs only | 1.117 | 0.3 | -2.19 | 19.7 | 0.20 | 72.1 | 52.4 | 5.4 | 4.4 | 0.00 |
| learned, probs + command (deployed) | 1.026 | 0.3 | -1.94 | 19.0 | 0.21 | 63.0 | 44.0 | 4.4 | 3.2 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.103 | [-0.157, -0.050] | ✓ |
| learned - reduced | correct direction % | -16.776 | [-23.863, -10.062] | ✗ |
| learned - reduced | direction precision | -0.040 | [-0.120, +0.000] |  |
| learned - reduced | moving during cue % | -28.958 | [-41.801, -16.105] | ✗ |
| learned - reduced | wrong direction % | -12.182 | [-22.227, -2.349] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.500 | [-0.767, -0.267] | ✓ |
| learned - reduced | RMS jerk | -22.945 | [-30.406, -15.321] | ✓ |
| learned - raw | tracking NRMSE | -0.145 | [-0.205, -0.083] | ✓ |
| learned - raw | correct direction % | -17.953 | [-25.892, -10.634] | ✗ |
| learned - raw | direction precision | -0.045 | [-0.134, +0.000] |  |
| learned - raw | moving during cue % | -39.567 | [-51.693, -27.271] | ✗ |
| learned - raw | wrong direction % | -21.614 | [-31.993, -11.433] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.467 | [-0.767, -0.200] | ✓ |
| learned - raw | RMS jerk | -112.714 | [-125.974, -99.830] | ✓ |
| reduced - raw | tracking NRMSE | -0.042 | [-0.063, -0.021] | ✓ |
| reduced - raw | correct direction % | -1.177 | [-3.582, +1.003] |  |
| reduced - raw | direction precision | -0.000 | [-0.025, +0.026] |  |
| reduced - raw | moving during cue % | -10.608 | [-15.563, -5.560] | ✗ |
| reduced - raw | wrong direction % | -9.432 | [-14.168, -4.785] | ✓ |
| reduced - raw | latency s | +0.423 | [+0.304, +0.524] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.200, +0.267] |  |
| reduced - raw | RMS jerk | -89.769 | [-105.088, -74.240] | ✓ |

One subject (S058), two held-out runs, simulation only.
