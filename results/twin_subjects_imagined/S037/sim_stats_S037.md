# Fair comparison and trial-level statistics - S037 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 147.1 | -2.55 | 19.8 | 0.30 | 57.7 | 37.9 | 12.2 | 29.3 | 0.50 |
| Butterworth, Phase 5 params | 0.910 | 0.4 | -2.09 | 16.4 | 0.31 | 46.9 | 30.5 | 10.2 | 10.9 | 0.69 |
| Butterworth, re-tuned on the same sim logs | 0.930 | 0.8 | -2.38 | 18.1 | 0.31 | 51.3 | 33.2 | 12.2 | 12.1 | 0.49 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 1.078 | 5.3 | -2.49 | 30.0 | 0.35 | 85.8 | 55.8 | 15.1 | 16.2 | 0.15 |
| learned, probs + command (deployed) | 1.087 | 5.5 | -2.52 | 32.0 | 0.36 | 90.4 | 58.4 | 17.6 | 21.8 | 0.07 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.009 | [-0.106, +0.120] |  |
| learned - reduced | correct direction % | +3.658 | [-3.774, +11.908] |  |
| learned - reduced | direction precision | -0.027 | [-0.276, +0.204] |  |
| learned - reduced | moving during cue % | +11.550 | [-4.012, +26.436] |  |
| learned - reduced | wrong direction % | +7.892 | [-9.034, +24.272] |  |
| learned - reduced | latency s | +0.336 | [-0.992, +1.696] |  |
| learned - reduced | false starts / trial | +0.667 | [+0.233, +1.133] | ✗ |
| learned - reduced | RMS jerk | +2.640 | [-6.602, +12.255] |  |
| learned - raw | tracking NRMSE | -0.049 | [-0.169, +0.060] |  |
| learned - raw | correct direction % | -7.073 | [-20.312, +6.086] |  |
| learned - raw | direction precision | -0.088 | [-0.326, +0.148] |  |
| learned - raw | moving during cue % | -10.314 | [-24.709, +4.794] |  |
| learned - raw | wrong direction % | -3.241 | [-20.966, +14.541] |  |
| learned - raw | latency s | -0.353 | [-1.783, +1.583] |  |
| learned - raw | false starts / trial | +0.267 | [-0.167, +0.733] |  |
| learned - raw | RMS jerk | -108.719 | [-126.885, -89.976] | ✓ |
| reduced - raw | tracking NRMSE | -0.058 | [-0.146, +0.034] |  |
| reduced - raw | correct direction % | -10.731 | [-19.664, -2.413] | ✗ |
| reduced - raw | direction precision | -0.079 | [-0.259, +0.081] |  |
| reduced - raw | moving during cue % | -21.864 | [-35.322, -8.526] | ✗ |
| reduced - raw | wrong direction % | -11.133 | [-25.029, +2.733] |  |
| reduced - raw | latency s | +1.048 | [-0.744, +2.368] |  |
| reduced - raw | false starts / trial | -0.400 | [-0.733, -0.067] | ✓ |
| reduced - raw | RMS jerk | -111.359 | [-127.766, -93.822] | ✓ |

One subject (S037), two held-out runs, simulation only.
