# Fair comparison and trial-level statistics - S012 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.936 | 119.7 | -2.58 | 25.8 | 0.41 | 61.1 | 35.3 | 5.9 | 17.9 | 2.12 |
| Butterworth, Phase 5 params | 0.895 | 1.6 | -2.32 | 24.3 | 0.42 | 54.3 | 30.0 | 13.7 | 14.8 | 1.06 |
| Butterworth, re-tuned on the same sim logs | 0.852 | 0.4 | -2.59 | 21.3 | 0.44 | 45.6 | 24.4 | 11.2 | 11.4 | 1.50 |
| learned, command history only | 0.806 | 0.3 | -2.23 | 19.9 | 0.46 | 43.5 | 23.6 | 10.7 | 9.9 | 1.50 |
| learned, decoder probs only | 0.747 | 0.3 | -1.68 | 11.1 | 0.49 | 28.2 | 17.0 | 3.4 | 4.6 | 2.81 |
| learned, probs + command (deployed) | 0.853 | 0.3 | -2.28 | 19.1 | 0.49 | 45.9 | 26.8 | 9.8 | 8.7 | 2.17 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.045 | [-0.084, -0.004] | ✓ |
| learned - reduced | correct direction % | -3.256 | [-8.277, +1.397] |  |
| learned - reduced | direction precision | +0.013 | [-0.009, +0.048] |  |
| learned - reduced | moving during cue % | -9.755 | [-19.279, -0.545] | ✗ |
| learned - reduced | wrong direction % | -6.499 | [-13.935, +0.499] |  |
| learned - reduced | latency s | +0.655 | [+0.137, +1.388] | ✗ |
| learned - reduced | false starts / trial | -0.067 | [-0.267, +0.100] |  |
| learned - reduced | RMS jerk | -3.142 | [-12.200, +5.897] |  |
| learned - raw | tracking NRMSE | -0.099 | [-0.161, -0.029] | ✓ |
| learned - raw | correct direction % | -7.028 | [-15.260, +1.459] |  |
| learned - raw | direction precision | +0.029 | [-0.011, +0.081] |  |
| learned - raw | moving during cue % | -23.396 | [-36.905, -9.500] | ✗ |
| learned - raw | wrong direction % | -16.368 | [-26.179, -6.792] | ✓ |
| learned - raw | latency s | +0.788 | [+0.162, +1.363] | ✗ |
| learned - raw | false starts / trial | +0.267 | [+0.000, +0.533] |  |
| learned - raw | RMS jerk | -80.054 | [-95.643, -64.007] | ✓ |
| reduced - raw | tracking NRMSE | -0.055 | [-0.096, -0.006] | ✓ |
| reduced - raw | correct direction % | -3.772 | [-8.082, +0.724] |  |
| reduced - raw | direction precision | +0.018 | [-0.016, +0.056] |  |
| reduced - raw | moving during cue % | -13.642 | [-19.522, -7.249] | ✗ |
| reduced - raw | wrong direction % | -9.869 | [-14.374, -5.339] | ✓ |
| reduced - raw | latency s | +0.233 | [-0.296, +0.651] |  |
| reduced - raw | false starts / trial | +0.333 | [+0.067, +0.600] | ✗ |
| reduced - raw | RMS jerk | -76.913 | [-93.519, -60.239] | ✓ |

One subject (S012), two held-out runs, simulation only.
