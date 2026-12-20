# Fair comparison and trial-level statistics - S102 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.810 | 107.6 | -2.74 | 11.4 | 0.35 | 36.3 | 24.9 | 4.3 | 19.1 | 1.87 |
| Butterworth, Phase 5 params | 0.773 | 1.4 | -1.87 | 9.9 | 0.39 | 28.9 | 18.9 | 4.4 | 9.7 | 2.25 |
| Butterworth, re-tuned on the same sim logs | 0.785 | 0.6 | -1.94 | 8.5 | 0.41 | 25.6 | 17.2 | 5.8 | 8.7 | 2.70 |
| learned, command history only | 0.859 | 7.7 | -2.14 | 6.1 | 0.27 | 33.1 | 27.1 | 11.6 | 17.9 | 1.69 |
| learned, decoder probs only | 0.804 | 5.4 | -1.96 | 4.5 | 0.14 | 30.0 | 25.5 | 3.9 | 7.0 | 2.13 |
| learned, probs + command (deployed) | 0.826 | 6.0 | -2.13 | 6.0 | 0.15 | 39.1 | 33.1 | 5.3 | 10.6 | 1.04 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.003 | [-0.064, +0.062] |  |
| learned - reduced | correct direction % | -1.093 | [-9.134, +6.032] |  |
| learned - reduced | direction precision | +0.128 | [-0.173, +0.441] |  |
| learned - reduced | moving during cue % | +7.362 | [+0.179, +14.006] | ✓ |
| learned - reduced | wrong direction % | +8.454 | [-0.589, +17.844] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.033 | [-0.167, +0.233] |  |
| learned - reduced | RMS jerk | -0.837 | [-8.448, +6.326] |  |
| learned - raw | tracking NRMSE | -0.010 | [-0.073, +0.047] |  |
| learned - raw | correct direction % | -7.634 | [-15.002, -1.329] | ✗ |
| learned - raw | direction precision | -0.087 | [-0.328, +0.175] |  |
| learned - raw | moving during cue % | -8.669 | [-17.054, -0.810] | ✗ |
| learned - raw | wrong direction % | -1.036 | [-10.722, +9.038] |  |
| learned - raw | latency s | -0.193 | [-0.880, +0.180] |  |
| learned - raw | false starts / trial | -0.067 | [-0.267, +0.167] |  |
| learned - raw | RMS jerk | -77.027 | [-96.775, -55.994] | ✓ |
| reduced - raw | tracking NRMSE | -0.013 | [-0.035, +0.007] |  |
| reduced - raw | correct direction % | -6.541 | [-10.269, -3.374] | ✗ |
| reduced - raw | direction precision | -0.118 | [-0.244, -0.008] | ✗ |
| reduced - raw | moving during cue % | -16.031 | [-20.850, -11.203] | ✗ |
| reduced - raw | wrong direction % | -9.490 | [-14.030, -5.388] | ✓ |
| reduced - raw | latency s | +1.007 | [+0.840, +1.100] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.267, +0.067] |  |
| reduced - raw | RMS jerk | -76.191 | [-95.195, -56.592] | ✓ |

One subject (S102), two held-out runs, simulation only.
