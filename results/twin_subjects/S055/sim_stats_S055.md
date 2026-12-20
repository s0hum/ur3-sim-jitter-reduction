# Fair comparison and trial-level statistics - S055 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.984 | 147.0 | -2.77 | 17.1 | 0.28 | 64.4 | 47.3 | 12.2 | 30.5 | 1.38 |
| Butterworth, Phase 5 params | 0.922 | 1.9 | -2.27 | 13.5 | 0.28 | 52.1 | 38.6 | 12.2 | 19.1 | 1.60 |
| Butterworth, re-tuned on the same sim logs | 0.899 | 1.1 | -2.17 | 12.0 | 0.28 | 47.3 | 35.2 | 11.7 | 16.7 | 1.79 |
| learned, command history only | 1.087 | 11.6 | -2.73 | 33.0 | 0.37 | 88.9 | 55.9 | 30.7 | 47.0 | 0.96 |
| learned, decoder probs only | 0.829 | 6.4 | -2.52 | 19.0 | 0.38 | 54.2 | 35.2 | 5.9 | 10.4 | 1.19 |
| learned, probs + command (deployed) | 0.822 | 6.9 | -2.73 | 24.9 | 0.44 | 57.8 | 32.9 | 6.8 | 13.8 | 1.07 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.154 | [-0.235, -0.073] | ✓ |
| learned - reduced | correct direction % | +3.121 | [-6.363, +12.586] |  |
| learned - reduced | direction precision | +0.219 | [+0.006, +0.447] | ✓ |
| learned - reduced | moving during cue % | -12.647 | [-24.372, -1.373] | ✗ |
| learned - reduced | wrong direction % | -15.768 | [-28.026, -4.333] | ✓ |
| learned - reduced | latency s | -0.623 | [-1.613, +0.270] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.600, +0.000] |  |
| learned - reduced | RMS jerk | +3.007 | [-8.408, +14.531] |  |
| learned - raw | tracking NRMSE | -0.228 | [-0.316, -0.138] | ✓ |
| learned - raw | correct direction % | -2.623 | [-12.698, +7.302] |  |
| learned - raw | direction precision | +0.217 | [+0.014, +0.415] | ✓ |
| learned - raw | moving during cue % | -32.155 | [-43.162, -21.218] | ✗ |
| learned - raw | wrong direction % | -29.531 | [-42.300, -16.809] | ✓ |
| learned - raw | latency s | -0.355 | [-0.955, +0.191] |  |
| learned - raw | false starts / trial | -0.367 | [-0.700, -0.033] | ✓ |
| learned - raw | RMS jerk | -111.342 | [-131.024, -94.493] | ✓ |
| reduced - raw | tracking NRMSE | -0.074 | [-0.096, -0.052] | ✓ |
| reduced - raw | correct direction % | -5.745 | [-9.230, -2.638] | ✗ |
| reduced - raw | direction precision | +0.007 | [-0.034, +0.054] |  |
| reduced - raw | moving during cue % | -19.508 | [-26.804, -12.821] | ✗ |
| reduced - raw | wrong direction % | -13.763 | [-18.902, -8.889] | ✓ |
| reduced - raw | latency s | +0.535 | [+0.331, +0.787] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.500, +0.333] |  |
| reduced - raw | RMS jerk | -114.349 | [-134.370, -94.933] | ✓ |

One subject (S055), two held-out runs, simulation only.
