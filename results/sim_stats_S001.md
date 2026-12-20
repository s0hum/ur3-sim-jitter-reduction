# Fair comparison and trial-level statistics - S001 (gazebo)

5 training and 6 test sessions (gazebo). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 0.994).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same gazebo training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 110.7 | -2.78 | 16.8 | 24.5 | 12.1 | 16.7 | 2.25 |
| Butterworth, Phase 5 params | 0.817 | 1.4 | -2.26 | 14.5 | 22.7 | 10.7 | 10.7 | 2.58 |
| Butterworth, re-tuned on the same sim logs | 0.810 | 0.8 | -2.20 | 13.8 | 22.1 | 9.8 | 9.8 | 2.71 |
| learned, command history only | 0.720 | 0.4 | -1.89 | 3.7 | 5.5 | 3.7 | 1.4 | 2.33 |
| learned, decoder probs only | 0.775 | 0.6 | -2.13 | 21.0 | 18.1 | 9.3 | 5.7 | 1.79 |
| learned, probs + command (deployed) | 0.784 | 0.6 | -2.11 | 20.1 | 21.4 | 10.3 | 8.6 | 1.73 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.040 | [-0.130, +0.048] |  |
| learned - reduced | correct direction % | +3.660 | [-7.380, +14.520] |  |
| learned - reduced | wrong direction % | -1.676 | [-13.853, +9.964] |  |
| learned - reduced | latency s | -1.120 | [-2.277, -0.237] | ✓ |
| learned - reduced | false starts / trial | +0.133 | [-0.133, +0.400] |  |
| learned - reduced | RMS jerk | -0.225 | [-10.850, +10.259] |  |
| learned - raw | tracking NRMSE | -0.073 | [-0.165, +0.017] |  |
| learned - raw | correct direction % | +0.580 | [-10.671, +11.246] |  |
| learned - raw | wrong direction % | -6.764 | [-20.858, +6.890] |  |
| learned - raw | latency s | -0.734 | [-1.660, +0.020] |  |
| learned - raw | false starts / trial | -0.133 | [-0.533, +0.233] |  |
| learned - raw | RMS jerk | -105.418 | [-127.619, -83.215] | ✓ |
| reduced - raw | tracking NRMSE | -0.033 | [-0.062, -0.008] | ✓ |
| reduced - raw | correct direction % | -3.081 | [-6.783, +1.219] |  |
| reduced - raw | wrong direction % | -5.089 | [-9.086, -1.296] | ✓ |
| reduced - raw | latency s | +0.544 | [+0.423, +0.673] | ✗ |
| reduced - raw | false starts / trial | -0.267 | [-0.567, +0.000] |  |
| reduced - raw | RMS jerk | -105.193 | [-127.147, -83.890] | ✓ |

One subject (S001), two held-out runs, simulation only.
