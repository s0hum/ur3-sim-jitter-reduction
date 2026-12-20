# Fair comparison and trial-level statistics - S033 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.75 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.933 | 131.5 | -2.68 | 13.8 | 0.27 | 49.9 | 36.0 | 6.3 | 21.6 | 2.13 |
| Butterworth, Phase 5 params | 0.905 | 2.3 | -2.11 | 9.7 | 0.26 | 36.7 | 26.9 | 11.2 | 13.6 | 2.27 |
| Butterworth, re-tuned on the same sim logs | 0.914 | 3.9 | -2.23 | 10.3 | 0.26 | 38.7 | 28.4 | 11.2 | 13.6 | 2.19 |
| learned, command history only | 1.164 | 10.4 | -2.71 | 22.4 | 0.24 | 92.8 | 70.4 | 28.3 | 40.0 | 1.29 |
| learned, decoder probs only | 0.880 | 6.7 | -2.39 | 16.6 | 0.29 | 55.2 | 38.6 | 6.3 | 15.5 | 1.18 |
| learned, probs + command (deployed) | 0.902 | 7.6 | -2.39 | 19.9 | 0.32 | 61.4 | 41.5 | 3.9 | 20.6 | 0.89 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.035 | [-0.137, +0.074] |  |
| learned - reduced | correct direction % | +6.448 | [-4.880, +18.323] |  |
| learned - reduced | direction precision | +0.066 | [-0.182, +0.308] |  |
| learned - reduced | moving during cue % | +15.199 | [+1.198, +29.121] | ✓ |
| learned - reduced | wrong direction % | +8.751 | [-3.580, +20.662] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.733, -0.033] | ✓ |
| learned - reduced | RMS jerk | -7.900 | [-16.789, +0.926] |  |
| learned - raw | tracking NRMSE | -0.064 | [-0.168, +0.045] |  |
| learned - raw | correct direction % | +1.950 | [-10.852, +15.110] |  |
| learned - raw | direction precision | +0.087 | [-0.132, +0.305] |  |
| learned - raw | moving during cue % | +1.165 | [-13.432, +16.097] |  |
| learned - raw | wrong direction % | -0.785 | [-14.166, +11.808] |  |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.033 | [-0.333, +0.300] |  |
| learned - raw | RMS jerk | -110.490 | [-122.271, -98.830] | ✓ |
| reduced - raw | tracking NRMSE | -0.029 | [-0.051, -0.007] | ✓ |
| reduced - raw | correct direction % | -4.498 | [-6.822, -2.379] | ✗ |
| reduced - raw | direction precision | -0.002 | [-0.058, +0.058] |  |
| reduced - raw | moving during cue % | -14.034 | [-17.495, -10.624] | ✗ |
| reduced - raw | wrong direction % | -9.536 | [-12.996, -6.100] | ✓ |
| reduced - raw | latency s | +0.584 | [+0.034, +1.012] | ✗ |
| reduced - raw | false starts / trial | +0.367 | [+0.100, +0.633] | ✗ |
| reduced - raw | RMS jerk | -102.590 | [-116.670, -87.488] | ✓ |

One subject (S033), two held-out runs, simulation only.
