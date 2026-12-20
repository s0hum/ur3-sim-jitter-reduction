# Fair comparison and trial-level statistics - S062 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.891 | 121.8 | -2.56 | 19.0 | 0.37 | 55.3 | 36.3 | 9.3 | 19.1 | 1.38 |
| Butterworth, Phase 5 params | 0.849 | 1.6 | -2.09 | 17.1 | 0.37 | 48.9 | 31.8 | 10.7 | 15.8 | 1.89 |
| Butterworth, re-tuned on the same sim logs | 0.833 | 1.0 | -1.92 | 16.0 | 0.37 | 45.1 | 29.0 | 11.2 | 14.5 | 2.07 |
| learned, command history only | 0.820 | 0.7 | -1.88 | 15.8 | 0.40 | 40.1 | 24.4 | 7.3 | 10.2 | 2.82 |
| learned, decoder probs only | 0.783 | 0.7 | -1.87 | 27.0 | 0.51 | 48.7 | 21.7 | 2.4 | 8.0 | 1.95 |
| learned, probs + command (deployed) | 0.909 | 0.7 | -2.18 | 25.8 | 0.42 | 56.1 | 30.3 | 4.9 | 9.9 | 2.23 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.016 | [-0.071, +0.041] |  |
| learned - reduced | correct direction % | +0.944 | [-3.738, +6.086] |  |
| learned - reduced | direction precision | -0.008 | [-0.097, +0.099] |  |
| learned - reduced | moving during cue % | -2.262 | [-11.159, +6.711] |  |
| learned - reduced | wrong direction % | -3.206 | [-10.735, +4.707] |  |
| learned - reduced | latency s | +0.156 | [-0.203, +0.460] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.533, -0.167] | ✓ |
| learned - reduced | RMS jerk | -9.043 | [-14.910, -3.715] | ✓ |
| learned - raw | tracking NRMSE | -0.066 | [-0.131, -0.003] | ✓ |
| learned - raw | correct direction % | -0.303 | [-6.106, +5.670] |  |
| learned - raw | direction precision | +0.022 | [-0.064, +0.131] |  |
| learned - raw | moving during cue % | -11.520 | [-22.522, -0.407] | ✗ |
| learned - raw | wrong direction % | -11.217 | [-20.911, -1.624] | ✓ |
| learned - raw | latency s | +0.618 | [+0.245, +0.937] | ✗ |
| learned - raw | false starts / trial | -0.300 | [-0.600, +0.000] |  |
| learned - raw | RMS jerk | -88.041 | [-104.990, -70.080] | ✓ |
| reduced - raw | tracking NRMSE | -0.050 | [-0.070, -0.031] | ✓ |
| reduced - raw | correct direction % | -1.247 | [-3.253, +0.844] |  |
| reduced - raw | direction precision | +0.028 | [-0.004, +0.082] |  |
| reduced - raw | moving during cue % | -9.258 | [-13.809, -4.588] | ✗ |
| reduced - raw | wrong direction % | -8.011 | [-11.923, -4.054] | ✓ |
| reduced - raw | latency s | +0.504 | [+0.413, +0.619] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.300, +0.367] |  |
| reduced - raw | RMS jerk | -78.998 | [-96.317, -61.631] | ✓ |

One subject (S062), two held-out runs, simulation only.
