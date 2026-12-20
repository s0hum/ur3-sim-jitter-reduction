# Fair comparison and trial-level statistics - S042 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.910 | 135.4 | -2.84 | 23.3 | 0.43 | 56.3 | 33.0 | 7.8 | 28.4 | 2.00 |
| Butterworth, Phase 5 params | 0.865 | 1.8 | -2.23 | 18.6 | 0.42 | 46.8 | 28.2 | 9.8 | 15.5 | 2.19 |
| Butterworth, re-tuned on the same sim logs | 0.854 | 1.0 | -2.22 | 17.3 | 0.42 | 43.7 | 26.4 | 8.3 | 14.8 | 2.32 |
| learned, command history only | 0.742 | 0.2 | -1.70 | 1.6 | 0.46 | 7.7 | 6.1 | 4.4 | 1.9 | 2.44 |
| learned, decoder probs only | 0.871 | 0.3 | -1.87 | 24.7 | 0.44 | 55.8 | 31.1 | 3.4 | 5.6 | 2.10 |
| learned, probs + command (deployed) | 0.891 | 0.3 | -1.92 | 24.8 | 0.41 | 59.6 | 34.8 | 2.9 | 6.8 | 1.92 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.000 | [-0.083, +0.086] |  |
| learned - reduced | correct direction % | +2.532 | [-9.512, +15.329] |  |
| learned - reduced | direction precision | +0.070 | [-0.156, +0.299] |  |
| learned - reduced | moving during cue % | +4.529 | [-5.889, +15.159] |  |
| learned - reduced | wrong direction % | +1.997 | [-5.941, +10.153] |  |
| learned - reduced | latency s | +1.155 | [+0.340, +1.970] | ✗ |
| learned - reduced | false starts / trial | -0.267 | [-0.533, -0.033] | ✓ |
| learned - reduced | RMS jerk | -4.265 | [-13.333, +5.017] |  |
| learned - raw | tracking NRMSE | -0.042 | [-0.132, +0.049] |  |
| learned - raw | correct direction % | -5.542 | [-18.640, +8.355] |  |
| learned - raw | direction precision | -0.006 | [-0.226, +0.218] |  |
| learned - raw | moving during cue % | -12.099 | [-23.293, -0.741] | ✗ |
| learned - raw | wrong direction % | -6.557 | [-17.258, +4.062] |  |
| learned - raw | latency s | +0.382 | [-0.576, +1.264] |  |
| learned - raw | false starts / trial | -0.233 | [-0.533, +0.067] |  |
| learned - raw | RMS jerk | -104.445 | [-123.629, -83.539] | ✓ |
| reduced - raw | tracking NRMSE | -0.043 | [-0.066, -0.019] | ✓ |
| reduced - raw | correct direction % | -8.074 | [-10.805, -5.319] | ✗ |
| reduced - raw | direction precision | -0.056 | [-0.103, -0.006] | ✗ |
| reduced - raw | moving during cue % | -16.628 | [-21.506, -11.837] | ✗ |
| reduced - raw | wrong direction % | -8.554 | [-13.418, -3.843] | ✓ |
| reduced - raw | latency s | +0.928 | [+0.517, +1.532] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.267] |  |
| reduced - raw | RMS jerk | -100.181 | [-118.014, -81.954] | ✓ |

One subject (S042), two held-out runs, simulation only.
