# Fair comparison and trial-level statistics - S102 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.988 | 142.9 | -3.51 | 4.8 | 0.10 | 52.0 | 47.2 | 6.8 | 23.0 | 1.44 |
| Butterworth, Phase 5 params | 0.950 | 3.2 | -2.47 | 4.2 | 0.10 | 46.0 | 41.7 | 20.5 | 18.2 | 1.56 |
| Butterworth, re-tuned on the same sim logs | 0.918 | 1.1 | -2.02 | 3.3 | 0.08 | 40.7 | 37.4 | 15.6 | 14.5 | 1.71 |
| learned, command history only | 0.870 | 3.1 | -2.32 | 1.8 | 0.07 | 29.7 | 27.9 | 12.2 | 7.0 | 2.26 |
| learned, decoder probs only | 0.889 | 3.1 | -2.40 | 0.0 | 0.00 | 36.1 | 36.1 | 12.2 | 6.8 | nan |
| learned, probs + command (deployed) | 0.925 | 4.0 | -2.35 | 0.2 | 0.00 | 46.1 | 45.9 | 16.6 | 11.2 | 2.16 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.008 | [-0.047, +0.032] |  |
| learned - reduced | correct direction % | -2.264 | [-4.964, -0.217] | ✗ |
| learned - reduced | direction precision | +0.000 | [+0.000, +0.000] |  |
| learned - reduced | moving during cue % | +3.278 | [-6.700, +12.785] |  |
| learned - reduced | wrong direction % | +5.542 | [-3.922, +14.571] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.500, +0.233] |  |
| learned - reduced | RMS jerk | -2.271 | [-7.197, +2.407] |  |
| learned - raw | tracking NRMSE | -0.083 | [-0.121, -0.043] | ✓ |
| learned - raw | correct direction % | -4.699 | [-8.728, -1.396] | ✗ |
| learned - raw | direction precision | +0.014 | [-0.008, +0.050] |  |
| learned - raw | moving during cue % | -14.737 | [-25.445, -3.835] | ✗ |
| learned - raw | wrong direction % | -10.037 | [-19.597, -0.381] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.567 | [+0.100, +1.100] | ✗ |
| learned - raw | RMS jerk | -116.034 | [-132.405, -98.292] | ✓ |
| reduced - raw | tracking NRMSE | -0.075 | [-0.092, -0.058] | ✓ |
| reduced - raw | correct direction % | -2.435 | [-4.711, -0.617] | ✗ |
| reduced - raw | direction precision | +0.004 | [-0.029, +0.044] |  |
| reduced - raw | moving during cue % | -18.015 | [-22.652, -13.217] | ✗ |
| reduced - raw | wrong direction % | -15.580 | [-20.023, -11.077] | ✓ |
| reduced - raw | latency s | +0.800 | [+0.360, +1.245] | ✗ |
| reduced - raw | false starts / trial | +0.700 | [+0.333, +1.100] | ✗ |
| reduced - raw | RMS jerk | -113.764 | [-130.814, -95.828] | ✓ |

One subject (S102), two held-out runs, simulation only.
