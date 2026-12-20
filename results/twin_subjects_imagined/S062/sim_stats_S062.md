# Fair comparison and trial-level statistics - S062 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.760 | 107.8 | -3.12 | 30.9 | 0.59 | 51.8 | 20.9 | 10.7 | 17.9 | 1.74 |
| Butterworth, Phase 5 params | 0.738 | 1.4 | -2.30 | 27.2 | 0.56 | 48.1 | 20.9 | 8.3 | 13.1 | 1.99 |
| Butterworth, re-tuned on the same sim logs | 0.726 | 0.4 | -1.99 | 20.9 | 0.54 | 38.5 | 17.6 | 4.9 | 8.7 | 1.99 |
| learned, command history only | 0.690 | 0.7 | -2.25 | 21.0 | 0.60 | 34.8 | 13.8 | 7.8 | 9.5 | 2.37 |
| learned, decoder probs only | 0.660 | 0.6 | -1.98 | 25.5 | 0.67 | 38.5 | 13.1 | 5.4 | 6.8 | 1.56 |
| learned, probs + command (deployed) | 0.644 | 0.6 | -2.04 | 27.1 | 0.73 | 36.6 | 9.5 | 6.8 | 7.3 | 1.19 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.062 | [-0.109, -0.020] | ✓ |
| learned - reduced | correct direction % | +4.925 | [-1.234, +12.281] |  |
| learned - reduced | direction precision | +0.050 | [-0.077, +0.205] |  |
| learned - reduced | moving during cue % | +2.148 | [-5.180, +10.009] |  |
| learned - reduced | wrong direction % | -2.777 | [-9.297, +3.242] |  |
| learned - reduced | latency s | +0.155 | [-0.035, +0.342] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.267, +0.167] |  |
| learned - reduced | RMS jerk | -2.902 | [-7.794, +1.696] |  |
| learned - raw | tracking NRMSE | -0.099 | [-0.150, -0.050] | ✓ |
| learned - raw | correct direction % | -5.866 | [-11.568, +0.584] |  |
| learned - raw | direction precision | -0.018 | [-0.134, +0.106] |  |
| learned - raw | moving during cue % | -15.564 | [-25.626, -5.328] | ✗ |
| learned - raw | wrong direction % | -9.698 | [-18.227, -1.438] | ✓ |
| learned - raw | latency s | +0.559 | [+0.119, +0.905] | ✗ |
| learned - raw | false starts / trial | -0.267 | [-0.533, -0.033] | ✓ |
| learned - raw | RMS jerk | -81.683 | [-96.292, -66.751] | ✓ |
| reduced - raw | tracking NRMSE | -0.037 | [-0.063, -0.010] | ✓ |
| reduced - raw | correct direction % | -10.791 | [-13.976, -7.760] | ✗ |
| reduced - raw | direction precision | -0.056 | [-0.124, +0.013] |  |
| reduced - raw | moving during cue % | -17.712 | [-22.968, -12.611] | ✗ |
| reduced - raw | wrong direction % | -6.921 | [-10.840, -3.383] | ✓ |
| reduced - raw | latency s | +0.815 | [+0.459, +1.305] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.500, +0.000] |  |
| reduced - raw | RMS jerk | -78.782 | [-93.296, -64.208] | ✓ |

One subject (S062), two held-out runs, simulation only.
