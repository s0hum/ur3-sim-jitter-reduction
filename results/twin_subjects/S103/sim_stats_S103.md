# Fair comparison and trial-level statistics - S103 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.842 | 129.8 | -2.73 | 45.6 | 0.71 | 64.2 | 18.6 | 12.1 | 23.9 | 0.38 |
| Butterworth, Phase 5 params | 0.787 | 1.7 | -2.28 | 45.2 | 0.73 | 61.3 | 16.2 | 14.9 | 16.0 | 0.65 |
| Butterworth, re-tuned on the same sim logs | 0.790 | 0.8 | -2.13 | 44.9 | 0.74 | 60.6 | 15.6 | 13.5 | 15.3 | 1.12 |
| learned, command history only | 0.740 | 0.7 | -2.24 | 39.7 | 0.78 | 49.6 | 10.0 | 9.8 | 8.8 | 0.90 |
| learned, decoder probs only | 0.795 | 0.6 | -2.13 | 42.5 | 0.70 | 59.0 | 16.6 | 10.3 | 6.7 | 0.86 |
| learned, probs + command (deployed) | 0.794 | 0.6 | -2.14 | 43.7 | 0.74 | 57.2 | 13.4 | 10.3 | 7.4 | 0.96 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.023 | [-0.099, +0.060] |  |
| learned - reduced | correct direction % | -13.783 | [-25.571, -3.673] | ✗ |
| learned - reduced | direction precision | -0.046 | [-0.195, +0.080] |  |
| learned - reduced | moving during cue % | -14.858 | [-29.068, -1.878] | ✗ |
| learned - reduced | wrong direction % | -1.074 | [-10.574, +9.081] |  |
| learned - reduced | latency s | +0.152 | [-0.179, +0.422] |  |
| learned - reduced | false starts / trial | -0.533 | [-0.867, -0.233] | ✓ |
| learned - reduced | RMS jerk | +0.267 | [-6.766, +7.422] |  |
| learned - raw | tracking NRMSE | -0.100 | [-0.191, -0.004] | ✓ |
| learned - raw | correct direction % | -16.825 | [-29.296, -5.418] | ✗ |
| learned - raw | direction precision | -0.011 | [-0.154, +0.114] |  |
| learned - raw | moving during cue % | -23.444 | [-38.771, -8.372] | ✗ |
| learned - raw | wrong direction % | -6.619 | [-17.933, +5.007] |  |
| learned - raw | latency s | +0.536 | [+0.296, +0.784] | ✗ |
| learned - raw | false starts / trial | -0.267 | [-0.500, -0.067] | ✓ |
| learned - raw | RMS jerk | -94.548 | [-111.833, -77.528] | ✓ |
| reduced - raw | tracking NRMSE | -0.077 | [-0.111, -0.044] | ✓ |
| reduced - raw | correct direction % | -3.042 | [-7.850, +1.475] |  |
| reduced - raw | direction precision | +0.040 | [+0.006, +0.078] | ✓ |
| reduced - raw | moving during cue % | -8.587 | [-16.504, -1.321] | ✗ |
| reduced - raw | wrong direction % | -5.545 | [-10.350, -1.050] | ✓ |
| reduced - raw | latency s | +0.407 | [+0.189, +0.661] | ✗ |
| reduced - raw | false starts / trial | +0.267 | [-0.067, +0.633] |  |
| reduced - raw | RMS jerk | -94.816 | [-111.535, -78.081] | ✓ |

One subject (S103), two held-out runs, simulation only.
