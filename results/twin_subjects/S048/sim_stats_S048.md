# Fair comparison and trial-level statistics - S048 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 128.3 | -2.54 | 9.2 | 0.15 | 63.6 | 54.4 | 5.9 | 19.1 | 1.57 |
| Butterworth, Phase 5 params | 0.938 | 1.7 | -2.22 | 8.1 | 0.14 | 55.8 | 47.7 | 9.3 | 13.8 | 1.46 |
| Butterworth, re-tuned on the same sim logs | 0.924 | 1.0 | -2.10 | 7.8 | 0.15 | 52.3 | 44.5 | 8.8 | 13.3 | 1.60 |
| learned, command history only | 0.773 | 0.4 | -2.05 | 2.0 | 0.09 | 20.5 | 18.5 | 10.2 | 5.6 | 2.29 |
| learned, decoder probs only | 0.823 | 0.4 | -2.35 | 3.9 | 0.10 | 32.2 | 28.3 | 7.3 | 5.1 | 1.84 |
| learned, probs + command (deployed) | 0.827 | 0.4 | -2.38 | 3.9 | 0.09 | 34.6 | 30.7 | 7.8 | 4.8 | 2.06 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.167 | [-0.211, -0.121] | ✓ |
| learned - reduced | correct direction % | -4.418 | [-9.121, -0.718] | ✗ |
| learned - reduced | direction precision | -0.021 | [-0.136, +0.075] |  |
| learned - reduced | moving during cue % | -26.250 | [-39.709, -12.796] | ✗ |
| learned - reduced | wrong direction % | -21.832 | [-35.083, -8.924] | ✓ |
| learned - reduced | latency s | +0.720 | [-0.120, +1.480] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.500, +0.100] |  |
| learned - reduced | RMS jerk | -5.519 | [-11.944, +0.796] |  |
| learned - raw | tracking NRMSE | -0.207 | [-0.247, -0.164] | ✓ |
| learned - raw | correct direction % | -5.428 | [-10.629, -1.282] | ✗ |
| learned - raw | direction precision | -0.001 | [-0.081, +0.072] |  |
| learned - raw | moving during cue % | -36.039 | [-48.336, -23.334] | ✗ |
| learned - raw | wrong direction % | -30.611 | [-42.451, -18.525] | ✓ |
| learned - raw | latency s | +1.140 | [+0.220, +1.820] | ✗ |
| learned - raw | false starts / trial | +0.033 | [-0.200, +0.300] |  |
| learned - raw | RMS jerk | -108.908 | [-119.908, -98.249] | ✓ |
| reduced - raw | tracking NRMSE | -0.040 | [-0.054, -0.025] | ✓ |
| reduced - raw | correct direction % | -1.010 | [-2.202, +0.075] |  |
| reduced - raw | direction precision | +0.019 | [-0.003, +0.051] |  |
| reduced - raw | moving during cue % | -9.789 | [-13.839, -5.632] | ✗ |
| reduced - raw | wrong direction % | -8.779 | [-12.620, -4.895] | ✓ |
| reduced - raw | latency s | +0.323 | [+0.170, +0.460] | ✗ |
| reduced - raw | false starts / trial | +0.233 | [+0.000, +0.467] |  |
| reduced - raw | RMS jerk | -103.390 | [-114.756, -92.230] | ✓ |

One subject (S048), two held-out runs, simulation only.
