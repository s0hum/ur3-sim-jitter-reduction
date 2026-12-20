# Fair comparison and trial-level statistics - S070 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.935 | 145.9 | -2.57 | 28.4 | 0.44 | 70.8 | 42.4 | 8.3 | 28.6 | 1.87 |
| Butterworth, Phase 5 params | 0.897 | 3.3 | -2.33 | 26.2 | 0.45 | 64.8 | 38.7 | 19.5 | 25.0 | 2.10 |
| Butterworth, re-tuned on the same sim logs | 0.884 | 1.9 | -2.24 | 24.7 | 0.45 | 61.2 | 36.5 | 15.1 | 17.9 | 1.81 |
| learned, command history only | 0.712 | 0.2 | -1.97 | 1.4 | 0.62 | 2.3 | 0.9 | 1.5 | 0.0 | 3.30 |
| learned, decoder probs only | 0.955 | 0.3 | -2.12 | 24.4 | 0.36 | 66.0 | 41.6 | 7.3 | 5.8 | 0.30 |
| learned, probs + command (deployed) | 0.950 | 0.3 | -2.09 | 25.2 | 0.37 | 69.2 | 44.0 | 8.3 | 5.6 | 1.46 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.094 | [-0.187, +0.007] |  |
| learned - reduced | correct direction % | -4.648 | [-13.733, +4.253] |  |
| learned - reduced | direction precision | -0.093 | [-0.278, +0.080] |  |
| learned - reduced | moving during cue % | -22.534 | [-36.286, -8.264] | ✗ |
| learned - reduced | wrong direction % | -17.886 | [-30.499, -5.468] | ✓ |
| learned - reduced | latency s | -0.862 | [-1.813, +0.011] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.333, +0.300] |  |
| learned - reduced | RMS jerk | +1.225 | [-8.212, +10.863] |  |
| learned - raw | tracking NRMSE | -0.118 | [-0.212, -0.017] | ✓ |
| learned - raw | correct direction % | -10.795 | [-20.639, -1.402] | ✗ |
| learned - raw | direction precision | -0.061 | [-0.243, +0.108] |  |
| learned - raw | moving during cue % | -35.429 | [-48.872, -21.857] | ✗ |
| learned - raw | wrong direction % | -24.633 | [-37.658, -11.564] | ✓ |
| learned - raw | latency s | -0.069 | [-1.105, +0.911] |  |
| learned - raw | false starts / trial | +0.100 | [-0.233, +0.467] |  |
| learned - raw | RMS jerk | -109.645 | [-125.828, -93.471] | ✓ |
| reduced - raw | tracking NRMSE | -0.024 | [-0.053, +0.005] |  |
| reduced - raw | correct direction % | -6.147 | [-9.040, -3.149] | ✗ |
| reduced - raw | direction precision | +0.011 | [-0.039, +0.056] |  |
| reduced - raw | moving during cue % | -12.895 | [-16.986, -8.839] | ✗ |
| reduced - raw | wrong direction % | -6.748 | [-10.730, -2.889] | ✓ |
| reduced - raw | latency s | +0.713 | [+0.567, +0.877] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.233, +0.467] |  |
| reduced - raw | RMS jerk | -110.870 | [-127.462, -94.116] | ✓ |

One subject (S070), two held-out runs, simulation only.
