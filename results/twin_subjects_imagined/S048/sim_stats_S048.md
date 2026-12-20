# Fair comparison and trial-level statistics - S048 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 82.4 | -2.54 | 23.3 | 0.43 | 30.4 | 7.1 | 6.8 | 8.0 | 0.76 |
| Butterworth, Phase 5 params | 0.764 | 1.8 | -2.10 | 21.8 | 0.43 | 29.0 | 7.2 | 11.7 | 6.5 | 1.10 |
| Butterworth, re-tuned on the same sim logs | 0.756 | 0.6 | -2.03 | 20.7 | 0.43 | 28.1 | 7.4 | 7.3 | 5.6 | 2.26 |
| learned, command history only | 1.098 | 5.8 | -2.54 | 43.4 | 0.48 | 89.9 | 46.5 | 9.8 | 14.3 | 0.48 |
| learned, decoder probs only | 1.081 | 5.5 | -2.50 | 35.7 | 0.38 | 96.6 | 60.9 | 13.7 | 9.9 | 0.00 |
| learned, probs + command (deployed) | 1.055 | 6.2 | -2.48 | 37.4 | 0.39 | 96.3 | 58.9 | 16.1 | 10.7 | 0.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.044 | [+0.013, +0.078] | ✗ |
| learned - reduced | correct direction % | +3.447 | [-0.464, +7.549] |  |
| learned - reduced | direction precision | -0.076 | [-0.156, -0.006] | ✗ |
| learned - reduced | moving during cue % | +7.897 | [+1.668, +14.791] | ✓ |
| learned - reduced | wrong direction % | +4.450 | [+1.339, +8.192] | ✗ |
| learned - reduced | latency s | -0.417 | [-0.974, +0.022] |  |
| learned - reduced | false starts / trial | +0.567 | [+0.100, +1.067] | ✗ |
| learned - reduced | RMS jerk | +3.649 | [-0.805, +8.611] |  |
| learned - raw | tracking NRMSE | +0.041 | [+0.005, +0.081] | ✗ |
| learned - raw | correct direction % | +1.791 | [-2.070, +5.824] |  |
| learned - raw | direction precision | -0.101 | [-0.181, -0.030] | ✗ |
| learned - raw | moving during cue % | +6.315 | [+0.491, +12.459] | ✓ |
| learned - raw | wrong direction % | +4.524 | [+1.055, +8.489] | ✗ |
| learned - raw | latency s | -0.029 | [-0.460, +0.286] |  |
| learned - raw | false starts / trial | +0.800 | [+0.300, +1.333] | ✗ |
| learned - raw | RMS jerk | -32.519 | [-48.372, -17.800] | ✓ |
| reduced - raw | tracking NRMSE | -0.003 | [-0.018, +0.012] |  |
| reduced - raw | correct direction % | -1.656 | [-3.873, +0.624] |  |
| reduced - raw | direction precision | -0.023 | [-0.059, +0.007] |  |
| reduced - raw | moving during cue % | -1.582 | [-4.218, +0.934] |  |
| reduced - raw | wrong direction % | +0.075 | [-1.350, +1.516] |  |
| reduced - raw | latency s | +0.388 | [+0.178, +0.706] | ✗ |
| reduced - raw | false starts / trial | +0.233 | [+0.033, +0.433] | ✗ |
| reduced - raw | RMS jerk | -36.168 | [-52.003, -21.399] | ✓ |

One subject (S048), two held-out runs, simulation only.
