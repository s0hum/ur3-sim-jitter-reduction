# Fair comparison and trial-level statistics - S065 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.960 | 145.1 | -3.00 | 16.8 | 0.32 | 53.0 | 36.3 | 10.3 | 28.1 | 1.44 |
| Butterworth, Phase 5 params | 0.885 | 1.1 | -2.64 | 14.0 | 0.33 | 43.6 | 29.6 | 15.9 | 16.9 | 1.04 |
| Butterworth, re-tuned on the same sim logs | 0.933 | 1.5 | -2.51 | 14.3 | 0.31 | 48.3 | 34.0 | 14.5 | 18.6 | 1.15 |
| learned, command history only | 1.112 | 9.9 | -2.82 | 17.2 | 0.22 | 77.8 | 60.6 | 24.3 | 36.3 | 1.29 |
| learned, decoder probs only | 0.874 | 6.7 | -2.27 | 10.2 | 0.23 | 44.9 | 34.7 | 9.8 | 14.6 | 2.03 |
| learned, probs + command (deployed) | 0.738 | 3.1 | -1.69 | 0.3 | 0.04 | 5.3 | 5.0 | 2.8 | 2.9 | 2.15 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.177 | [-0.231, -0.122] | ✓ |
| learned - reduced | correct direction % | -14.184 | [-22.418, -6.112] | ✗ |
| learned - reduced | direction precision | +0.057 | [-0.264, +0.448] |  |
| learned - reduced | moving during cue % | -39.349 | [-50.517, -27.613] | ✗ |
| learned - reduced | wrong direction % | -25.165 | [-36.831, -14.692] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.967 | [-1.300, -0.633] | ✓ |
| learned - reduced | RMS jerk | -18.778 | [-26.716, -11.072] | ✓ |
| learned - raw | tracking NRMSE | -0.230 | [-0.283, -0.177] | ✓ |
| learned - raw | correct direction % | -15.019 | [-23.679, -6.988] | ✗ |
| learned - raw | direction precision | +0.132 | [-0.081, +0.357] |  |
| learned - raw | moving during cue % | -48.045 | [-57.908, -37.184] | ✗ |
| learned - raw | wrong direction % | -33.027 | [-42.749, -23.556] | ✓ |
| learned - raw | latency s | +0.565 | [-0.625, +1.550] |  |
| learned - raw | false starts / trial | -0.600 | [-0.867, -0.367] | ✓ |
| learned - raw | RMS jerk | -126.343 | [-141.103, -111.634] | ✓ |
| reduced - raw | tracking NRMSE | -0.054 | [-0.088, -0.017] | ✓ |
| reduced - raw | correct direction % | -0.835 | [-5.686, +4.820] |  |
| reduced - raw | direction precision | +0.069 | [-0.009, +0.153] |  |
| reduced - raw | moving during cue % | -8.697 | [-16.778, -0.360] | ✗ |
| reduced - raw | wrong direction % | -7.862 | [-15.009, +0.002] |  |
| reduced - raw | latency s | +0.449 | [-0.245, +0.985] |  |
| reduced - raw | false starts / trial | +0.367 | [+0.033, +0.733] | ✗ |
| reduced - raw | RMS jerk | -107.565 | [-124.239, -90.498] | ✓ |

One subject (S065), two held-out runs, simulation only.
