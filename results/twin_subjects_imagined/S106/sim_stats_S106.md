# Fair comparison and trial-level statistics - S106 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 118.2 | -2.97 | 11.4 | 0.21 | 52.7 | 41.4 | 7.5 | 20.3 | 2.00 |
| Butterworth, Phase 5 params | 0.913 | 1.6 | -2.05 | 9.4 | 0.21 | 44.5 | 35.2 | 8.9 | 14.3 | 2.33 |
| Butterworth, re-tuned on the same sim logs | 0.901 | 0.9 | -1.91 | 8.4 | 0.20 | 41.3 | 32.9 | 9.8 | 12.9 | 2.71 |
| learned, command history only | 0.858 | 1.1 | -2.11 | 15.9 | 0.38 | 44.2 | 28.4 | 11.7 | 17.4 | 2.00 |
| learned, decoder probs only | 1.002 | 1.0 | -2.13 | 23.1 | 0.33 | 72.0 | 48.9 | 8.4 | 11.7 | 1.62 |
| learned, probs + command (deployed) | 0.962 | 1.1 | -2.19 | 24.0 | 0.36 | 68.9 | 44.9 | 14.0 | 16.7 | 2.20 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.054 | [-0.153, +0.047] |  |
| learned - reduced | correct direction % | +14.983 | [+4.532, +25.078] | ✓ |
| learned - reduced | direction precision | +0.113 | [-0.102, +0.330] |  |
| learned - reduced | moving during cue % | +13.970 | [+2.214, +25.795] | ✓ |
| learned - reduced | wrong direction % | -1.012 | [-15.319, +13.122] |  |
| learned - reduced | latency s | -0.896 | [-1.592, -0.036] | ✓ |
| learned - reduced | false starts / trial | -0.033 | [-0.400, +0.367] |  |
| learned - reduced | RMS jerk | +2.903 | [-6.928, +12.494] |  |
| learned - raw | tracking NRMSE | -0.078 | [-0.179, +0.024] |  |
| learned - raw | correct direction % | +11.866 | [-0.187, +23.390] |  |
| learned - raw | direction precision | +0.160 | [-0.083, +0.386] |  |
| learned - raw | moving during cue % | +2.544 | [-11.376, +16.632] |  |
| learned - raw | wrong direction % | -9.322 | [-25.856, +6.906] |  |
| learned - raw | latency s | -0.408 | [-1.048, +0.392] |  |
| learned - raw | false starts / trial | +0.167 | [-0.133, +0.467] |  |
| learned - raw | RMS jerk | -77.919 | [-98.700, -56.050] | ✓ |
| reduced - raw | tracking NRMSE | -0.023 | [-0.052, +0.007] |  |
| reduced - raw | correct direction % | -3.117 | [-5.782, -0.713] | ✗ |
| reduced - raw | direction precision | -0.006 | [-0.101, +0.076] |  |
| reduced - raw | moving during cue % | -11.426 | [-16.187, -6.467] | ✗ |
| reduced - raw | wrong direction % | -8.309 | [-13.339, -3.285] | ✓ |
| reduced - raw | latency s | +0.647 | [+0.507, +0.778] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [-0.200, +0.567] |  |
| reduced - raw | RMS jerk | -80.822 | [-98.253, -64.029] | ✓ |

One subject (S106), two held-out runs, simulation only.
