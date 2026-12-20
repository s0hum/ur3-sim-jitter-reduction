# Fair comparison and trial-level statistics - S024 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.824 | 96.7 | -2.37 | 8.9 | 0.30 | 28.1 | 19.2 | 6.3 | 12.8 | 1.56 |
| Butterworth, Phase 5 params | 0.791 | 1.3 | -1.85 | 7.5 | 0.31 | 23.4 | 15.9 | 5.9 | 8.0 | 1.75 |
| Butterworth, re-tuned on the same sim logs | 0.783 | 0.7 | -1.78 | 7.1 | 0.31 | 22.2 | 15.1 | 6.8 | 7.5 | 1.90 |
| learned, command history only | 0.717 | 0.2 | -1.79 | 0.1 | 0.50 | 0.9 | 0.7 | 1.0 | 0.5 | 3.82 |
| learned, decoder probs only | 0.839 | 0.5 | -2.42 | 19.6 | 0.56 | 35.2 | 15.5 | 4.4 | 3.2 | 1.64 |
| learned, probs + command (deployed) | 0.781 | 0.6 | -1.77 | 7.1 | 0.42 | 16.4 | 9.3 | 5.4 | 3.6 | 2.36 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.024 | [-0.074, +0.025] |  |
| learned - reduced | correct direction % | +0.462 | [-5.086, +5.888] |  |
| learned - reduced | direction precision | -0.005 | [-0.255, +0.245] |  |
| learned - reduced | moving during cue % | -6.082 | [-14.483, +1.834] |  |
| learned - reduced | wrong direction % | -6.544 | [-13.740, -0.390] | ✓ |
| learned - reduced | latency s | +0.020 | [-0.110, +0.190] |  |
| learned - reduced | false starts / trial | +0.133 | [-0.067, +0.367] |  |
| learned - reduced | RMS jerk | -4.541 | [-10.332, +1.197] |  |
| learned - raw | tracking NRMSE | -0.047 | [-0.099, +0.004] |  |
| learned - raw | correct direction % | -2.820 | [-9.455, +3.579] |  |
| learned - raw | direction precision | +0.047 | [-0.134, +0.247] |  |
| learned - raw | moving during cue % | -14.871 | [-23.669, -6.224] | ✗ |
| learned - raw | wrong direction % | -12.051 | [-18.866, -5.931] | ✓ |
| learned - raw | latency s | +0.636 | [-0.128, +1.588] |  |
| learned - raw | false starts / trial | +0.033 | [-0.200, +0.267] |  |
| learned - raw | RMS jerk | -70.152 | [-88.487, -52.300] | ✓ |
| reduced - raw | tracking NRMSE | -0.023 | [-0.047, +0.002] |  |
| reduced - raw | correct direction % | -3.282 | [-6.069, -1.042] | ✗ |
| reduced - raw | direction precision | -0.033 | [-0.121, +0.041] |  |
| reduced - raw | moving during cue % | -8.789 | [-13.405, -4.307] | ✗ |
| reduced - raw | wrong direction % | -5.508 | [-9.189, -2.021] | ✓ |
| reduced - raw | latency s | +0.840 | [+0.420, +1.380] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.267, +0.100] |  |
| reduced - raw | RMS jerk | -65.611 | [-85.134, -46.905] | ✓ |

One subject (S024), two held-out runs, simulation only.
