# Fair comparison and trial-level statistics - S021 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.006 | 148.9 | -2.66 | 19.6 | 0.37 | 52.9 | 33.3 | 12.1 | 27.7 | 1.00 |
| Butterworth, Phase 5 params | 0.933 | 1.1 | -2.23 | 14.9 | 0.33 | 44.5 | 29.5 | 13.5 | 12.9 | 1.77 |
| Butterworth, re-tuned on the same sim logs | 0.934 | 1.1 | -2.23 | 14.9 | 0.33 | 44.5 | 29.5 | 12.6 | 12.9 | 1.87 |
| learned, command history only | 0.693 | 0.2 | -2.08 | 0.4 | 1.00 | 0.4 | 0.0 | 0.5 | 0.0 | 1.62 |
| learned, decoder probs only | 0.742 | 0.1 | -1.72 | 8.6 | 0.52 | 16.4 | 7.8 | 1.9 | 0.2 | 1.61 |
| learned, probs + command (deployed) | 0.826 | 0.4 | -2.13 | 22.9 | 0.53 | 44.1 | 21.1 | 7.9 | 7.6 | 0.07 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.090 | [-0.192, +0.012] |  |
| learned - reduced | correct direction % | -2.652 | [-12.263, +6.642] |  |
| learned - reduced | direction precision | -0.142 | [-0.654, +0.368] |  |
| learned - reduced | moving during cue % | -10.369 | [-23.368, +3.034] |  |
| learned - reduced | wrong direction % | -7.716 | [-18.451, +3.225] |  |
| learned - reduced | latency s | -1.107 | [-2.480, +0.220] |  |
| learned - reduced | false starts / trial | +0.200 | [-0.100, +0.500] |  |
| learned - reduced | RMS jerk | -3.072 | [-10.766, +4.624] |  |
| learned - raw | tracking NRMSE | -0.225 | [-0.320, -0.131] | ✓ |
| learned - raw | correct direction % | -9.532 | [-17.152, -1.748] | ✗ |
| learned - raw | direction precision | +0.058 | [-0.259, +0.362] |  |
| learned - raw | moving during cue % | -32.225 | [-45.519, -17.965] | ✗ |
| learned - raw | wrong direction % | -22.693 | [-34.796, -10.237] | ✓ |
| learned - raw | latency s | -0.683 | [-1.540, +0.160] |  |
| learned - raw | false starts / trial | -0.367 | [-0.733, +0.000] |  |
| learned - raw | RMS jerk | -123.143 | [-141.654, -105.559] | ✓ |
| reduced - raw | tracking NRMSE | -0.134 | [-0.213, -0.049] | ✓ |
| reduced - raw | correct direction % | -6.879 | [-16.120, +2.681] |  |
| reduced - raw | direction precision | -0.000 | [-0.195, +0.196] |  |
| reduced - raw | moving during cue % | -21.856 | [-33.092, -10.919] | ✗ |
| reduced - raw | wrong direction % | -14.977 | [-25.068, -4.789] | ✓ |
| reduced - raw | latency s | +1.223 | [+0.583, +1.849] | ✗ |
| reduced - raw | false starts / trial | -0.567 | [-0.833, -0.267] | ✓ |
| reduced - raw | RMS jerk | -120.071 | [-139.860, -101.036] | ✓ |

One subject (S021), two held-out runs, simulation only.
