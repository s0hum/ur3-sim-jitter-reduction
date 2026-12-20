# Fair comparison and trial-level statistics - S076 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.123 | 155.8 | -2.72 | 5.0 | 0.08 | 68.1 | 63.0 | 9.8 | 31.3 | 0.62 |
| Butterworth, Phase 5 params | 1.058 | 2.0 | -2.82 | 3.6 | 0.07 | 60.1 | 56.5 | 19.0 | 19.1 | 0.56 |
| Butterworth, re-tuned on the same sim logs | 1.017 | 0.5 | -2.19 | 4.0 | 0.08 | 57.4 | 53.4 | 12.7 | 14.1 | 0.63 |
| learned, command history only | 0.729 | 1.8 | -1.57 | 0.0 | 0.00 | 3.6 | 3.6 | 0.5 | 0.2 | nan |
| learned, decoder probs only | 1.200 | 8.5 | -2.49 | 11.2 | 0.13 | 92.6 | 81.4 | 16.6 | 15.0 | 1.84 |
| learned, probs + command (deployed) | 1.214 | 8.8 | -2.48 | 8.9 | 0.10 | 92.8 | 83.9 | 19.5 | 23.8 | 2.05 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.085 | [-0.019, +0.197] |  |
| learned - reduced | correct direction % | +1.413 | [-3.660, +6.387] |  |
| learned - reduced | direction precision | -0.155 | [-0.313, -0.020] | ✗ |
| learned - reduced | moving during cue % | +12.075 | [-6.443, +29.582] |  |
| learned - reduced | wrong direction % | +10.662 | [-8.266, +28.837] |  |
| learned - reduced | latency s | +0.313 | [-2.980, +3.520] |  |
| learned - reduced | false starts / trial | +2.667 | [+1.867, +3.500] | ✗ |
| learned - reduced | RMS jerk | +30.812 | [+20.414, +40.813] | ✗ |
| learned - raw | tracking NRMSE | -0.082 | [-0.169, +0.012] |  |
| learned - raw | correct direction % | +0.420 | [-4.562, +4.674] |  |
| learned - raw | direction precision | -0.006 | [-0.084, +0.067] |  |
| learned - raw | moving during cue % | -14.694 | [-32.425, +4.250] |  |
| learned - raw | wrong direction % | -15.114 | [-32.805, +3.821] |  |
| learned - raw | latency s | +0.300 | [-1.380, +3.280] |  |
| learned - raw | false starts / trial | +2.367 | [+1.600, +3.133] | ✗ |
| learned - raw | RMS jerk | -85.330 | [-102.985, -67.962] | ✓ |
| reduced - raw | tracking NRMSE | -0.168 | [-0.215, -0.120] | ✓ |
| reduced - raw | correct direction % | -0.993 | [-5.181, +2.724] |  |
| reduced - raw | direction precision | +0.065 | [-0.004, +0.142] |  |
| reduced - raw | moving during cue % | -26.769 | [-40.703, -12.752] | ✗ |
| reduced - raw | wrong direction % | -25.775 | [-38.723, -12.790] | ✓ |
| reduced - raw | latency s | +1.147 | [-0.240, +2.080] |  |
| reduced - raw | false starts / trial | -0.300 | [-0.633, +0.000] |  |
| reduced - raw | RMS jerk | -116.142 | [-133.781, -98.762] | ✓ |

One subject (S076), two held-out runs, simulation only.
