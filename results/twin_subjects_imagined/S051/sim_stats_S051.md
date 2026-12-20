# Fair comparison and trial-level statistics - S051 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.026 | 164.1 | -2.65 | 9.2 | 0.15 | 61.4 | 52.3 | 12.3 | 33.2 | 1.44 |
| Butterworth, Phase 5 params | 0.968 | 3.7 | -2.58 | 8.0 | 0.15 | 52.9 | 44.9 | 24.2 | 22.4 | 1.66 |
| Butterworth, re-tuned on the same sim logs | 0.910 | 0.5 | -2.36 | 6.6 | 0.15 | 44.5 | 37.9 | 14.7 | 12.3 | 1.27 |
| learned, command history only | 0.935 | 2.9 | -2.45 | 6.8 | 0.16 | 42.7 | 35.9 | 16.6 | 13.7 | 1.36 |
| learned, decoder probs only | 1.133 | 2.0 | -2.97 | 9.2 | 0.12 | 84.6 | 75.5 | 9.0 | 7.9 | 0.26 |
| learned, probs + command (deployed) | 1.133 | 3.0 | -2.51 | 10.8 | 0.13 | 85.9 | 75.1 | 18.0 | 17.6 | 1.14 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.047 | [-0.037, +0.128] |  |
| learned - reduced | correct direction % | +0.808 | [-7.457, +8.049] |  |
| learned - reduced | direction precision | +0.048 | [-0.100, +0.204] |  |
| learned - reduced | moving during cue % | +10.296 | [-8.780, +27.863] |  |
| learned - reduced | wrong direction % | +9.488 | [-8.438, +26.506] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.700 | [+0.300, +1.133] | ✗ |
| learned - reduced | RMS jerk | +4.728 | [-4.873, +14.359] |  |
| learned - raw | tracking NRMSE | -0.069 | [-0.142, +0.003] |  |
| learned - raw | correct direction % | -3.061 | [-10.510, +3.812] |  |
| learned - raw | direction precision | +0.055 | [-0.079, +0.196] |  |
| learned - raw | moving during cue % | -10.399 | [-27.672, +5.976] |  |
| learned - raw | wrong direction % | -7.338 | [-24.843, +9.647] |  |
| learned - raw | latency s | +1.264 | [+0.016, +2.520] | ✗ |
| learned - raw | false starts / trial | +0.467 | [-0.033, +1.033] |  |
| learned - raw | RMS jerk | -123.501 | [-143.096, -103.724] | ✓ |
| reduced - raw | tracking NRMSE | -0.116 | [-0.172, -0.063] | ✓ |
| reduced - raw | correct direction % | -3.869 | [-7.436, -0.417] | ✗ |
| reduced - raw | direction precision | -0.045 | [-0.103, +0.011] |  |
| reduced - raw | moving during cue % | -20.695 | [-32.325, -9.576] | ✗ |
| reduced - raw | wrong direction % | -16.826 | [-27.815, -6.045] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.233 | [-0.733, +0.233] |  |
| reduced - raw | RMS jerk | -128.229 | [-145.179, -111.083] | ✓ |

One subject (S051), two held-out runs, simulation only.
