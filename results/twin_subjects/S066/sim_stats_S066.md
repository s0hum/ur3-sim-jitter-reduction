# Fair comparison and trial-level statistics - S066 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.969 | 141.8 | -2.99 | 38.7 | 0.48 | 80.8 | 42.1 | 9.3 | 32.0 | 1.31 |
| Butterworth, Phase 5 params | 0.904 | 1.9 | -2.48 | 37.1 | 0.50 | 74.5 | 37.4 | 11.2 | 26.2 | 1.57 |
| Butterworth, re-tuned on the same sim logs | 0.883 | 1.1 | -2.35 | 35.9 | 0.50 | 71.9 | 36.0 | 12.1 | 24.6 | 1.71 |
| learned, command history only | 1.036 | 9.5 | -2.67 | 35.0 | 0.38 | 91.6 | 56.6 | 17.3 | 39.8 | 0.45 |
| learned, decoder probs only | 0.999 | 7.7 | -2.50 | 35.3 | 0.38 | 93.8 | 58.5 | 17.7 | 23.6 | 1.15 |
| learned, probs + command (deployed) | 1.041 | 9.1 | -2.59 | 31.5 | 0.34 | 93.3 | 61.7 | 14.9 | 36.5 | 1.35 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.045 | [-0.028, +0.123] |  |
| learned - reduced | correct direction % | -7.322 | [-18.467, +3.266] |  |
| learned - reduced | direction precision | -0.104 | [-0.247, +0.029] |  |
| learned - reduced | moving during cue % | +3.543 | [-8.513, +15.279] |  |
| learned - reduced | wrong direction % | +10.865 | [-0.234, +22.575] |  |
| learned - reduced | latency s | -0.393 | [-0.973, +0.172] |  |
| learned - reduced | false starts / trial | +0.533 | [+0.133, +0.967] | ✗ |
| learned - reduced | RMS jerk | +2.045 | [-6.815, +10.805] |  |
| learned - raw | tracking NRMSE | -0.027 | [-0.092, +0.039] |  |
| learned - raw | correct direction % | -12.374 | [-22.344, -2.958] | ✗ |
| learned - raw | direction precision | -0.063 | [-0.183, +0.047] |  |
| learned - raw | moving during cue % | -9.322 | [-18.590, -0.930] | ✗ |
| learned - raw | wrong direction % | +3.052 | [-5.568, +12.759] |  |
| learned - raw | latency s | +0.090 | [-0.469, +0.633] |  |
| learned - raw | false starts / trial | +0.733 | [+0.333, +1.133] | ✗ |
| learned - raw | RMS jerk | -104.416 | [-118.464, -90.470] | ✓ |
| reduced - raw | tracking NRMSE | -0.072 | [-0.115, -0.031] | ✓ |
| reduced - raw | correct direction % | -5.052 | [-9.300, -0.401] | ✗ |
| reduced - raw | direction precision | +0.030 | [-0.046, +0.114] |  |
| reduced - raw | moving during cue % | -12.865 | [-18.952, -7.000] | ✗ |
| reduced - raw | wrong direction % | -7.812 | [-13.608, -1.869] | ✓ |
| reduced - raw | latency s | +0.413 | [+0.061, +0.718] | ✗ |
| reduced - raw | false starts / trial | +0.200 | [-0.101, +0.500] |  |
| reduced - raw | RMS jerk | -106.461 | [-120.232, -93.026] | ✓ |

One subject (S066), two held-out runs, simulation only.
