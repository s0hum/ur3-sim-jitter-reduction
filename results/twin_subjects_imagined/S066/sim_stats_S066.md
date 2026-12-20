# Fair comparison and trial-level statistics - S066 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 128.3 | -2.84 | 10.6 | 0.18 | 51.5 | 41.0 | 11.7 | 19.6 | 2.25 |
| Butterworth, Phase 5 params | 0.897 | 1.0 | -2.26 | 9.0 | 0.17 | 45.2 | 36.2 | 13.1 | 11.9 | 1.23 |
| Butterworth, re-tuned on the same sim logs | 0.897 | 1.0 | -2.26 | 9.0 | 0.17 | 45.2 | 36.2 | 13.1 | 11.9 | 1.23 |
| learned, command history only | 0.838 | 0.4 | -2.10 | 5.3 | 0.23 | 28.7 | 23.4 | 8.4 | 8.1 | 0.97 |
| learned, decoder probs only | 1.053 | 0.3 | -2.31 | 27.4 | 0.35 | 75.4 | 48.0 | 8.9 | 7.9 | 0.00 |
| learned, probs + command (deployed) | 1.047 | 0.4 | -2.37 | 24.4 | 0.33 | 71.8 | 47.4 | 11.2 | 10.3 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.011 | [-0.063, +0.088] |  |
| learned - reduced | correct direction % | +8.635 | [-1.298, +17.607] |  |
| learned - reduced | direction precision | +0.049 | [-0.089, +0.184] |  |
| learned - reduced | moving during cue % | +2.456 | [-12.459, +17.382] |  |
| learned - reduced | wrong direction % | -6.179 | [-18.633, +6.350] |  |
| learned - reduced | latency s | -0.860 | [-1.720, -0.120] | ✓ |
| learned - reduced | false starts / trial | +0.167 | [-0.233, +0.567] |  |
| learned - reduced | RMS jerk | +7.516 | [-0.768, +15.685] |  |
| learned - raw | tracking NRMSE | -0.047 | [-0.120, +0.027] |  |
| learned - raw | correct direction % | +6.815 | [-2.839, +15.876] |  |
| learned - raw | direction precision | +0.007 | [-0.123, +0.140] |  |
| learned - raw | moving during cue % | -3.294 | [-18.922, +12.670] |  |
| learned - raw | wrong direction % | -10.108 | [-23.003, +2.795] |  |
| learned - raw | latency s | -0.769 | [-1.566, -0.100] | ✓ |
| learned - raw | false starts / trial | +0.267 | [-0.100, +0.633] |  |
| learned - raw | RMS jerk | -84.908 | [-106.843, -61.966] | ✓ |
| reduced - raw | tracking NRMSE | -0.058 | [-0.086, -0.034] | ✓ |
| reduced - raw | correct direction % | -1.820 | [-4.029, +0.152] |  |
| reduced - raw | direction precision | -0.021 | [-0.051, +0.009] |  |
| reduced - raw | moving during cue % | -5.749 | [-9.824, -2.024] | ✗ |
| reduced - raw | wrong direction % | -3.929 | [-7.592, -0.425] | ✓ |
| reduced - raw | latency s | +0.448 | [+0.225, +0.675] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.133, +0.367] |  |
| reduced - raw | RMS jerk | -92.424 | [-113.339, -71.529] | ✓ |

One subject (S066), two held-out runs, simulation only.
