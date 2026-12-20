# Fair comparison and trial-level statistics - S077 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.134 | 175.2 | -2.61 | 15.0 | 0.20 | 75.8 | 60.7 | 8.3 | 40.5 | 0.62 |
| Butterworth, Phase 5 params | 1.082 | 3.9 | -2.50 | 13.0 | 0.19 | 67.2 | 54.2 | 23.4 | 29.1 | 0.51 |
| Butterworth, re-tuned on the same sim logs | 1.041 | 0.5 | -2.58 | 9.8 | 0.16 | 63.3 | 53.4 | 15.1 | 18.7 | 0.75 |
| learned, command history only | 1.148 | 10.4 | -2.73 | 16.1 | 0.20 | 81.8 | 65.7 | 19.0 | 34.7 | 0.85 |
| learned, decoder probs only | 0.812 | 4.2 | -2.15 | 6.9 | 0.29 | 23.3 | 16.4 | 7.3 | 1.5 | 0.78 |
| learned, probs + command (deployed) | 0.935 | 4.9 | -2.29 | 7.5 | 0.20 | 38.0 | 30.6 | 9.8 | 6.1 | 1.63 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.239 | [-0.326, -0.153] | ✓ |
| learned - reduced | correct direction % | -9.129 | [-17.310, -2.329] | ✗ |
| learned - reduced | direction precision | +0.076 | [-0.135, +0.292] |  |
| learned - reduced | moving during cue % | -43.278 | [-58.829, -26.927] | ✗ |
| learned - reduced | wrong direction % | -34.149 | [-49.835, -18.192] | ✓ |
| learned - reduced | latency s | +1.087 | [-0.560, +3.020] |  |
| learned - reduced | false starts / trial | +0.167 | [-0.167, +0.533] |  |
| learned - reduced | RMS jerk | +3.259 | [-5.527, +12.282] |  |
| learned - raw | tracking NRMSE | -0.343 | [-0.427, -0.257] | ✓ |
| learned - raw | correct direction % | -12.454 | [-19.588, -6.108] | ✗ |
| learned - raw | direction precision | +0.085 | [-0.027, +0.205] |  |
| learned - raw | moving during cue % | -61.622 | [-75.231, -47.042] | ✗ |
| learned - raw | wrong direction % | -49.168 | [-62.653, -35.404] | ✓ |
| learned - raw | latency s | +0.412 | [-0.960, +1.772] |  |
| learned - raw | false starts / trial | +0.200 | [-0.133, +0.533] |  |
| learned - raw | RMS jerk | -126.257 | [-148.709, -101.995] | ✓ |
| reduced - raw | tracking NRMSE | -0.104 | [-0.174, -0.036] | ✓ |
| reduced - raw | correct direction % | -3.326 | [-10.842, +4.705] |  |
| reduced - raw | direction precision | -0.033 | [-0.154, +0.097] |  |
| reduced - raw | moving during cue % | -18.345 | [-32.031, -5.808] | ✗ |
| reduced - raw | wrong direction % | -15.019 | [-28.245, -2.441] | ✓ |
| reduced - raw | latency s | +0.773 | [+0.087, +1.447] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.300] |  |
| reduced - raw | RMS jerk | -129.515 | [-150.582, -107.028] | ✓ |

One subject (S077), two held-out runs, simulation only.
