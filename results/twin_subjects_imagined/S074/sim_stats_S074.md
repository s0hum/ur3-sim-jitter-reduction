# Fair comparison and trial-level statistics - S074 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.059 | 138.3 | -2.80 | 8.9 | 0.19 | 55.3 | 46.3 | 10.2 | 21.8 | 0.81 |
| Butterworth, Phase 5 params | 0.987 | 0.9 | -2.47 | 10.1 | 0.23 | 51.5 | 41.4 | 14.1 | 13.6 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 0.979 | 1.1 | -2.34 | 8.6 | 0.21 | 48.0 | 39.4 | 14.6 | 12.4 | 1.10 |
| learned, command history only | 0.718 | 1.0 | -1.53 | 1.2 | 0.53 | 2.2 | 1.0 | 0.5 | 0.0 | 3.28 |
| learned, decoder probs only | 1.220 | 7.6 | -2.61 | 22.2 | 0.23 | 95.8 | 73.6 | 16.1 | 17.7 | 1.17 |
| learned, probs + command (deployed) | 0.840 | 3.8 | -2.25 | 4.3 | 0.35 | 25.6 | 21.3 | 6.3 | 4.8 | 2.25 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.070 | [-0.183, +0.042] |  |
| learned - reduced | correct direction % | -3.902 | [-13.994, +5.711] |  |
| learned - reduced | direction precision | +0.003 | [-0.286, +0.289] |  |
| learned - reduced | moving during cue % | -14.798 | [-29.726, -0.159] | ✗ |
| learned - reduced | wrong direction % | -10.895 | [-24.867, +2.390] |  |
| learned - reduced | latency s | +1.460 | [+0.000, +3.360] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.300, +0.333] |  |
| learned - reduced | RMS jerk | -5.282 | [-13.122, +2.396] |  |
| learned - raw | tracking NRMSE | -0.257 | [-0.360, -0.157] | ✓ |
| learned - raw | correct direction % | +0.212 | [-8.890, +8.840] |  |
| learned - raw | direction precision | +0.140 | [-0.139, +0.407] |  |
| learned - raw | moving during cue % | -31.353 | [-47.961, -14.247] | ✗ |
| learned - raw | wrong direction % | -31.566 | [-46.718, -16.373] | ✓ |
| learned - raw | latency s | +0.240 | [-0.225, +0.785] |  |
| learned - raw | false starts / trial | -0.267 | [-0.600, +0.033] |  |
| learned - raw | RMS jerk | -105.090 | [-126.515, -83.654] | ✓ |
| reduced - raw | tracking NRMSE | -0.187 | [-0.270, -0.108] | ✓ |
| reduced - raw | correct direction % | +4.115 | [-4.154, +13.026] |  |
| reduced - raw | direction precision | +0.164 | [+0.013, +0.341] | ✓ |
| reduced - raw | moving during cue % | -16.556 | [-29.296, -4.280] | ✗ |
| reduced - raw | wrong direction % | -20.670 | [-31.289, -10.593] | ✓ |
| reduced - raw | latency s | -0.112 | [-1.928, +1.276] |  |
| reduced - raw | false starts / trial | -0.267 | [-0.600, +0.067] |  |
| reduced - raw | RMS jerk | -99.808 | [-119.558, -80.209] | ✓ |

One subject (S074), two held-out runs, simulation only.
