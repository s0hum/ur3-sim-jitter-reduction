# Fair comparison and trial-level statistics - S025 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 134.5 | -2.63 | 12.1 | 0.18 | 63.9 | 51.8 | 9.8 | 23.5 | 2.44 |
| Butterworth, Phase 5 params | 0.963 | 3.0 | -2.22 | 10.4 | 0.18 | 56.9 | 46.5 | 14.6 | 19.9 | 2.66 |
| Butterworth, re-tuned on the same sim logs | 0.941 | 0.9 | -1.99 | 9.1 | 0.17 | 51.6 | 42.5 | 7.3 | 12.4 | 2.31 |
| learned, command history only | 0.896 | 0.4 | -2.01 | 6.4 | 0.16 | 39.3 | 32.9 | 6.8 | 9.7 | 1.76 |
| learned, decoder probs only | 0.907 | 0.4 | -2.13 | 15.1 | 0.33 | 47.1 | 32.0 | 8.8 | 10.2 | 2.00 |
| learned, probs + command (deployed) | 0.962 | 0.4 | -2.13 | 13.5 | 0.25 | 55.1 | 41.6 | 8.8 | 11.2 | 2.52 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.052 | [-0.126, +0.026] |  |
| learned - reduced | correct direction % | -1.322 | [-7.502, +4.126] |  |
| learned - reduced | direction precision | +0.075 | [-0.094, +0.257] |  |
| learned - reduced | moving during cue % | -7.536 | [-18.761, +3.973] |  |
| learned - reduced | wrong direction % | -6.215 | [-18.811, +6.594] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.200, +0.367] |  |
| learned - reduced | RMS jerk | -1.096 | [-8.233, +5.475] |  |
| learned - raw | tracking NRMSE | -0.133 | [-0.213, -0.054] | ✓ |
| learned - raw | correct direction % | -7.294 | [-13.943, -1.532] | ✗ |
| learned - raw | direction precision | +0.053 | [-0.104, +0.227] |  |
| learned - raw | moving during cue % | -31.473 | [-42.301, -20.719] | ✗ |
| learned - raw | wrong direction % | -24.179 | [-36.486, -11.891] | ✓ |
| learned - raw | latency s | +0.330 | [-0.560, +1.335] |  |
| learned - raw | false starts / trial | -0.167 | [-0.433, +0.100] |  |
| learned - raw | RMS jerk | -109.610 | [-125.053, -93.487] | ✓ |
| reduced - raw | tracking NRMSE | -0.082 | [-0.115, -0.052] | ✓ |
| reduced - raw | correct direction % | -5.972 | [-9.506, -2.990] | ✗ |
| reduced - raw | direction precision | -0.035 | [-0.094, +0.029] |  |
| reduced - raw | moving during cue % | -23.937 | [-30.282, -18.339] | ✗ |
| reduced - raw | wrong direction % | -17.965 | [-23.705, -12.980] | ✓ |
| reduced - raw | latency s | +0.657 | [+0.447, +0.827] | ✗ |
| reduced - raw | false starts / trial | -0.233 | [-0.533, +0.067] |  |
| reduced - raw | RMS jerk | -108.513 | [-123.350, -92.818] | ✓ |

One subject (S025), two held-out runs, simulation only.
