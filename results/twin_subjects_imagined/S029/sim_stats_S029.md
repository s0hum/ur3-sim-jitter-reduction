# Fair comparison and trial-level statistics - S029 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.768 | 96.2 | -2.50 | 47.3 | 0.79 | 59.8 | 12.5 | 5.2 | 16.4 | 1.88 |
| Butterworth, Phase 5 params | 0.770 | 1.3 | -2.11 | 42.6 | 0.77 | 55.6 | 13.0 | 4.7 | 13.5 | 2.20 |
| Butterworth, re-tuned on the same sim logs | 0.771 | 0.8 | -2.02 | 40.3 | 0.75 | 53.8 | 13.4 | 4.7 | 13.0 | 2.34 |
| learned, command history only | 0.825 | 0.3 | -1.94 | 32.4 | 0.69 | 47.7 | 15.3 | 4.3 | 9.6 | 2.70 |
| learned, decoder probs only | 0.777 | 0.3 | -2.07 | 58.4 | 0.85 | 68.5 | 10.1 | 5.7 | 8.4 | 1.18 |
| learned, probs + command (deployed) | 0.784 | 0.3 | -2.17 | 50.3 | 0.83 | 60.2 | 9.9 | 7.1 | 9.4 | 1.32 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.027 | [-0.107, +0.048] |  |
| learned - reduced | correct direction % | +9.948 | [+1.247, +19.435] | ✓ |
| learned - reduced | direction precision | +0.005 | [-0.086, +0.098] |  |
| learned - reduced | moving during cue % | +8.369 | [+0.238, +16.827] | ✓ |
| learned - reduced | wrong direction % | -1.578 | [-7.114, +4.038] |  |
| learned - reduced | latency s | -0.358 | [-0.839, +0.063] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.167, +0.300] |  |
| learned - reduced | RMS jerk | +3.252 | [-4.329, +10.497] |  |
| learned - raw | tracking NRMSE | -0.035 | [-0.124, +0.045] |  |
| learned - raw | correct direction % | +1.026 | [-7.419, +9.909] |  |
| learned - raw | direction precision | +0.019 | [-0.059, +0.098] |  |
| learned - raw | moving during cue % | -3.315 | [-10.736, +4.448] |  |
| learned - raw | wrong direction % | -4.341 | [-9.495, +0.304] |  |
| learned - raw | latency s | +0.206 | [-0.210, +0.569] |  |
| learned - raw | false starts / trial | +0.100 | [-0.133, +0.333] |  |
| learned - raw | RMS jerk | -67.478 | [-80.533, -54.022] | ✓ |
| reduced - raw | tracking NRMSE | -0.008 | [-0.034, +0.017] |  |
| reduced - raw | correct direction % | -8.922 | [-11.848, -5.862] | ✗ |
| reduced - raw | direction precision | +0.003 | [-0.052, +0.061] |  |
| reduced - raw | moving during cue % | -11.684 | [-16.947, -6.654] | ✗ |
| reduced - raw | wrong direction % | -2.763 | [-6.837, +1.159] |  |
| reduced - raw | latency s | +0.543 | [+0.410, +0.722] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.167, +0.233] |  |
| reduced - raw | RMS jerk | -70.730 | [-84.175, -57.022] | ✓ |

One subject (S029), two held-out runs, simulation only.
