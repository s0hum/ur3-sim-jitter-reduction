# Fair comparison and trial-level statistics - S061 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.946 | 144.2 | -2.62 | 20.3 | 0.35 | 61.3 | 41.1 | 9.3 | 32.0 | 2.01 |
| Butterworth, Phase 5 params | 0.888 | 1.9 | -2.08 | 16.5 | 0.34 | 51.9 | 35.4 | 14.9 | 20.3 | 2.21 |
| Butterworth, re-tuned on the same sim logs | 0.888 | 1.9 | -2.08 | 16.5 | 0.34 | 51.9 | 35.4 | 14.9 | 20.3 | 2.21 |
| learned, command history only | 1.050 | 8.9 | -2.64 | 30.9 | 0.36 | 86.7 | 55.8 | 16.8 | 36.5 | 1.58 |
| learned, decoder probs only | 0.735 | 4.8 | -1.86 | 9.9 | 0.41 | 24.1 | 14.2 | 2.3 | 9.3 | 1.45 |
| learned, probs + command (deployed) | 0.776 | 5.4 | -2.28 | 12.8 | 0.37 | 34.2 | 21.5 | 4.7 | 11.5 | 1.35 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.150 | [-0.198, -0.105] | ✓ |
| learned - reduced | correct direction % | -1.240 | [-7.033, +4.305] |  |
| learned - reduced | direction precision | +0.049 | [-0.089, +0.198] |  |
| learned - reduced | moving during cue % | -16.832 | [-29.594, -4.991] | ✗ |
| learned - reduced | wrong direction % | -15.592 | [-27.123, -5.307] | ✓ |
| learned - reduced | latency s | -0.577 | [-0.833, -0.347] | ✓ |
| learned - reduced | false starts / trial | -0.367 | [-0.667, -0.100] | ✓ |
| learned - reduced | RMS jerk | -9.105 | [-16.704, -1.903] | ✓ |
| learned - raw | tracking NRMSE | -0.185 | [-0.240, -0.132] | ✓ |
| learned - raw | correct direction % | -5.890 | [-11.045, -0.898] | ✗ |
| learned - raw | direction precision | +0.033 | [-0.096, +0.168] |  |
| learned - raw | moving during cue % | -28.767 | [-39.390, -18.076] | ✗ |
| learned - raw | wrong direction % | -22.877 | [-33.249, -13.073] | ✓ |
| learned - raw | latency s | -0.023 | [-0.240, +0.145] |  |
| learned - raw | false starts / trial | -0.300 | [-0.533, -0.033] | ✓ |
| learned - raw | RMS jerk | -122.899 | [-137.802, -108.198] | ✓ |
| reduced - raw | tracking NRMSE | -0.035 | [-0.055, -0.014] | ✓ |
| reduced - raw | correct direction % | -4.650 | [-7.222, -2.009] | ✗ |
| reduced - raw | direction precision | -0.018 | [-0.059, +0.023] |  |
| reduced - raw | moving during cue % | -11.935 | [-16.436, -7.311] | ✗ |
| reduced - raw | wrong direction % | -7.285 | [-10.952, -3.740] | ✓ |
| reduced - raw | latency s | +0.428 | [+0.242, +0.575] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.233, +0.367] |  |
| reduced - raw | RMS jerk | -113.794 | [-131.851, -96.400] | ✓ |

One subject (S061), two held-out runs, simulation only.
