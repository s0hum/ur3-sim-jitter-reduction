# Fair comparison and trial-level statistics - S007 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.825 | 111.0 | -2.54 | 48.0 | 0.71 | 67.5 | 19.6 | 10.7 | 20.5 | 1.37 |
| Butterworth, Phase 5 params | 0.799 | 1.4 | -2.57 | 44.4 | 0.70 | 63.1 | 18.8 | 11.7 | 15.5 | 1.64 |
| Butterworth, re-tuned on the same sim logs | 0.783 | 0.4 | -2.28 | 39.8 | 0.69 | 57.9 | 18.0 | 10.7 | 12.9 | 1.77 |
| learned, command history only | 0.721 | 0.2 | -2.37 | 28.1 | 0.67 | 41.9 | 13.8 | 7.9 | 9.5 | 2.27 |
| learned, decoder probs only | 0.705 | 0.2 | -2.15 | 47.5 | 0.75 | 62.4 | 14.8 | 4.7 | 6.9 | 1.37 |
| learned, probs + command (deployed) | 0.720 | 0.2 | -2.16 | 46.3 | 0.76 | 60.6 | 14.3 | 7.0 | 8.1 | 1.11 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.077 | [-0.127, -0.026] | ✓ |
| learned - reduced | correct direction % | -0.840 | [-8.435, +7.173] |  |
| learned - reduced | direction precision | +0.039 | [-0.067, +0.138] |  |
| learned - reduced | moving during cue % | -2.666 | [-12.072, +6.998] |  |
| learned - reduced | wrong direction % | -1.826 | [-8.023, +5.122] |  |
| learned - reduced | latency s | +0.059 | [-0.438, +0.480] |  |
| learned - reduced | false starts / trial | -0.667 | [-0.933, -0.400] | ✓ |
| learned - reduced | RMS jerk | -4.491 | [-9.604, +0.358] |  |
| learned - raw | tracking NRMSE | -0.135 | [-0.201, -0.068] | ✓ |
| learned - raw | correct direction % | -5.798 | [-14.655, +3.750] |  |
| learned - raw | direction precision | +0.087 | [-0.037, +0.203] |  |
| learned - raw | moving during cue % | -13.755 | [-24.368, -2.642] | ✗ |
| learned - raw | wrong direction % | -7.957 | [-16.266, +0.829] |  |
| learned - raw | latency s | +0.330 | [-0.193, +0.786] |  |
| learned - raw | false starts / trial | -0.367 | [-0.700, -0.033] | ✓ |
| learned - raw | RMS jerk | -88.728 | [-99.162, -78.910] | ✓ |
| reduced - raw | tracking NRMSE | -0.058 | [-0.090, -0.027] | ✓ |
| reduced - raw | correct direction % | -4.958 | [-7.395, -2.086] | ✗ |
| reduced - raw | direction precision | +0.052 | [-0.006, +0.116] |  |
| reduced - raw | moving during cue % | -11.089 | [-15.707, -6.574] | ✗ |
| reduced - raw | wrong direction % | -6.131 | [-10.497, -1.918] | ✓ |
| reduced - raw | latency s | +0.274 | [+0.045, +0.438] | ✗ |
| reduced - raw | false starts / trial | +0.300 | [+0.033, +0.567] | ✗ |
| reduced - raw | RMS jerk | -84.237 | [-95.666, -72.888] | ✓ |

One subject (S007), two held-out runs, simulation only.
