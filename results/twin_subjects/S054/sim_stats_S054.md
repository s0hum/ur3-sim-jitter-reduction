# Fair comparison and trial-level statistics - S054 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 101.7 | -2.66 | 32.1 | 0.70 | 46.0 | 13.9 | 3.4 | 15.5 | 2.00 |
| Butterworth, Phase 5 params | 0.706 | 1.3 | -1.85 | 26.4 | 0.71 | 36.9 | 10.5 | 2.9 | 9.7 | 2.57 |
| Butterworth, re-tuned on the same sim logs | 0.706 | 1.3 | -1.85 | 26.4 | 0.71 | 36.9 | 10.5 | 2.9 | 9.7 | 2.57 |
| learned, command history only | 0.656 | 1.0 | -1.90 | 19.5 | 0.71 | 27.1 | 7.6 | 3.4 | 7.8 | 2.57 |
| learned, decoder probs only | 0.669 | 0.9 | -1.89 | 37.8 | 0.73 | 51.3 | 13.5 | 2.0 | 8.2 | 1.55 |
| learned, probs + command (deployed) | 0.664 | 0.8 | -1.94 | 25.1 | 0.70 | 35.3 | 10.2 | 2.9 | 7.0 | 2.16 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.059 | [-0.117, -0.002] | ✓ |
| learned - reduced | correct direction % | -1.235 | [-8.511, +6.263] |  |
| learned - reduced | direction precision | -0.043 | [-0.197, +0.101] |  |
| learned - reduced | moving during cue % | -1.528 | [-9.155, +6.726] |  |
| learned - reduced | wrong direction % | -0.293 | [-5.833, +5.400] |  |
| learned - reduced | latency s | -0.497 | [-0.945, -0.148] | ✓ |
| learned - reduced | false starts / trial | -0.133 | [-0.300, +0.000] |  |
| learned - reduced | RMS jerk | -5.596 | [-11.599, -0.198] | ✓ |
| learned - raw | tracking NRMSE | -0.069 | [-0.132, -0.008] | ✓ |
| learned - raw | correct direction % | -7.321 | [-14.760, +0.283] |  |
| learned - raw | direction precision | -0.038 | [-0.192, +0.104] |  |
| learned - raw | moving during cue % | -11.148 | [-19.247, -2.428] | ✗ |
| learned - raw | wrong direction % | -3.827 | [-10.011, +2.402] |  |
| learned - raw | latency s | +0.133 | [-0.275, +0.458] |  |
| learned - raw | false starts / trial | -0.067 | [-0.267, +0.100] |  |
| learned - raw | RMS jerk | -87.888 | [-99.016, -76.338] | ✓ |
| reduced - raw | tracking NRMSE | -0.010 | [-0.024, +0.004] |  |
| reduced - raw | correct direction % | -6.085 | [-7.804, -4.319] | ✗ |
| reduced - raw | direction precision | +0.004 | [-0.027, +0.038] |  |
| reduced - raw | moving during cue % | -9.620 | [-11.933, -7.466] | ✗ |
| reduced - raw | wrong direction % | -3.534 | [-5.234, -1.995] | ✓ |
| reduced - raw | latency s | +0.569 | [+0.353, +0.843] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.100, +0.233] |  |
| reduced - raw | RMS jerk | -82.292 | [-95.086, -68.958] | ✓ |

One subject (S054), two held-out runs, simulation only.
