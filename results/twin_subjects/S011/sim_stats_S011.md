# Fair comparison and trial-level statistics - S011 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.004 | 144.1 | -2.93 | 17.1 | 0.34 | 53.5 | 36.4 | 9.3 | 29.1 | 1.74 |
| Butterworth, Phase 5 params | 0.960 | 3.3 | -2.44 | 15.8 | 0.34 | 48.1 | 32.3 | 19.0 | 22.5 | 1.90 |
| Butterworth, re-tuned on the same sim logs | 0.947 | 0.9 | -2.12 | 15.4 | 0.33 | 47.0 | 31.6 | 11.7 | 15.5 | 0.73 |
| learned, command history only | 0.708 | 0.5 | -1.46 | 0.3 | 1.00 | 0.3 | 0.0 | 0.0 | 0.0 | 2.92 |
| learned, decoder probs only | 0.942 | 2.8 | -2.07 | 20.2 | 0.29 | 48.5 | 28.3 | 1.0 | 1.0 | 0.06 |
| learned, probs + command (deployed) | 0.941 | 5.5 | -2.26 | 23.8 | 0.35 | 56.9 | 33.0 | 11.2 | 6.1 | 0.97 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.145 | [-0.235, -0.058] | ✓ |
| learned - reduced | correct direction % | -1.842 | [-11.345, +7.209] |  |
| learned - reduced | direction precision | -0.055 | [-0.331, +0.223] |  |
| learned - reduced | moving during cue % | -18.259 | [-35.275, -1.539] | ✗ |
| learned - reduced | wrong direction % | -16.417 | [-31.875, -2.176] | ✓ |
| learned - reduced | latency s | -0.010 | [-1.160, +0.890] |  |
| learned - reduced | false starts / trial | -0.167 | [-0.567, +0.233] |  |
| learned - reduced | RMS jerk | +4.453 | [-5.443, +14.378] |  |
| learned - raw | tracking NRMSE | -0.200 | [-0.283, -0.121] | ✓ |
| learned - raw | correct direction % | -6.598 | [-16.532, +3.592] |  |
| learned - raw | direction precision | +0.000 | [-0.210, +0.220] |  |
| learned - raw | moving during cue % | -30.697 | [-46.972, -14.256] | ✗ |
| learned - raw | wrong direction % | -24.099 | [-38.682, -10.437] | ✓ |
| learned - raw | latency s | +0.709 | [-0.483, +1.694] |  |
| learned - raw | false starts / trial | -0.200 | [-0.533, +0.167] |  |
| learned - raw | RMS jerk | -103.111 | [-127.720, -77.149] | ✓ |
| reduced - raw | tracking NRMSE | -0.056 | [-0.099, -0.014] | ✓ |
| reduced - raw | correct direction % | -4.756 | [-9.341, +0.139] |  |
| reduced - raw | direction precision | +0.011 | [-0.070, +0.101] |  |
| reduced - raw | moving during cue % | -12.439 | [-18.982, -6.001] | ✗ |
| reduced - raw | wrong direction % | -7.683 | [-13.498, -1.902] | ✓ |
| reduced - raw | latency s | +0.724 | [+0.394, +1.072] | ✗ |
| reduced - raw | false starts / trial | -0.033 | [-0.333, +0.267] |  |
| reduced - raw | RMS jerk | -107.564 | [-127.663, -86.675] | ✓ |

One subject (S011), two held-out runs, simulation only.
