# Fair comparison and trial-level statistics - S060 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.890 | 120.7 | -3.25 | 25.7 | 0.44 | 56.7 | 31.0 | 11.2 | 18.4 | 1.12 |
| Butterworth, Phase 5 params | 0.859 | 2.7 | -2.61 | 24.4 | 0.45 | 53.0 | 28.7 | 16.6 | 17.2 | 1.16 |
| Butterworth, re-tuned on the same sim logs | 0.832 | 0.9 | -2.30 | 23.1 | 0.45 | 48.7 | 25.6 | 12.2 | 11.2 | 1.49 |
| learned, command history only | 1.066 | 9.1 | -2.66 | 29.9 | 0.34 | 87.9 | 57.9 | 24.4 | 32.2 | 1.09 |
| learned, decoder probs only | 0.721 | 3.4 | -2.11 | 9.8 | 0.44 | 13.2 | 3.4 | 5.4 | 2.4 | 0.99 |
| learned, probs + command (deployed) | 0.778 | 5.5 | -2.75 | 12.8 | 0.36 | 27.9 | 15.1 | 4.9 | 6.8 | 1.76 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.095 | [-0.162, -0.029] | ✓ |
| learned - reduced | correct direction % | -8.060 | [-17.408, +0.409] |  |
| learned - reduced | direction precision | -0.047 | [-0.222, +0.135] |  |
| learned - reduced | moving during cue % | -19.791 | [-33.293, -6.779] | ✗ |
| learned - reduced | wrong direction % | -11.731 | [-24.046, -0.325] | ✓ |
| learned - reduced | latency s | +0.422 | [-0.000, +0.813] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.567, -0.100] | ✓ |
| learned - reduced | RMS jerk | -7.172 | [-13.919, -1.347] | ✓ |
| learned - raw | tracking NRMSE | -0.135 | [-0.205, -0.069] | ✓ |
| learned - raw | correct direction % | -11.573 | [-21.331, -2.403] | ✗ |
| learned - raw | direction precision | -0.001 | [-0.195, +0.189] |  |
| learned - raw | moving during cue % | -31.136 | [-44.166, -18.308] | ✗ |
| learned - raw | wrong direction % | -19.564 | [-31.867, -8.017] | ✓ |
| learned - raw | latency s | +0.569 | [-0.029, +1.120] |  |
| learned - raw | false starts / trial | -0.467 | [-0.733, -0.233] | ✓ |
| learned - raw | RMS jerk | -102.124 | [-114.943, -88.993] | ✓ |
| reduced - raw | tracking NRMSE | -0.040 | [-0.068, -0.014] | ✓ |
| reduced - raw | correct direction % | -3.513 | [-7.145, +0.369] |  |
| reduced - raw | direction precision | +0.043 | [-0.035, +0.139] |  |
| reduced - raw | moving during cue % | -11.345 | [-16.377, -6.105] | ✗ |
| reduced - raw | wrong direction % | -7.832 | [-11.980, -4.001] | ✓ |
| reduced - raw | latency s | +0.315 | [-0.076, +0.611] |  |
| reduced - raw | false starts / trial | -0.133 | [-0.400, +0.133] |  |
| reduced - raw | RMS jerk | -94.952 | [-108.255, -81.361] | ✓ |

One subject (S060), two held-out runs, simulation only.
