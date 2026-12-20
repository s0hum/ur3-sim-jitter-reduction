# Fair comparison and trial-level statistics - S043 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 137.4 | -2.81 | 33.4 | 0.54 | 58.2 | 24.8 | 10.7 | 25.7 | 1.00 |
| Butterworth, Phase 5 params | 0.837 | 2.2 | -2.50 | 31.3 | 0.56 | 52.6 | 21.2 | 11.2 | 12.8 | 0.83 |
| Butterworth, re-tuned on the same sim logs | 0.823 | 3.1 | -2.37 | 31.1 | 0.55 | 53.5 | 22.5 | 18.0 | 20.8 | 1.49 |
| learned, command history only | 0.910 | 0.5 | -2.20 | 36.6 | 0.49 | 74.8 | 38.2 | 12.7 | 13.8 | 0.84 |
| learned, decoder probs only | 0.881 | 0.4 | -1.91 | 37.0 | 0.50 | 73.7 | 36.7 | 6.3 | 11.2 | 1.07 |
| learned, probs + command (deployed) | 0.867 | 0.4 | -1.92 | 38.3 | 0.54 | 71.5 | 33.2 | 7.8 | 11.4 | 1.15 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.016 | [-0.087, +0.056] |  |
| learned - reduced | correct direction % | -4.653 | [-14.958, +5.009] |  |
| learned - reduced | direction precision | -0.072 | [-0.222, +0.063] |  |
| learned - reduced | moving during cue % | +2.743 | [-9.572, +14.202] |  |
| learned - reduced | wrong direction % | +7.396 | [-1.708, +16.726] |  |
| learned - reduced | latency s | -0.053 | [-0.721, +0.539] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.533, +0.133] |  |
| learned - reduced | RMS jerk | -2.240 | [-10.147, +5.585] |  |
| learned - raw | tracking NRMSE | -0.034 | [-0.101, +0.032] |  |
| learned - raw | correct direction % | -9.158 | [-18.455, -0.035] | ✗ |
| learned - raw | direction precision | -0.082 | [-0.226, +0.060] |  |
| learned - raw | moving during cue % | -4.815 | [-17.215, +6.811] |  |
| learned - raw | wrong direction % | +4.343 | [-4.550, +13.655] |  |
| learned - raw | latency s | +0.405 | [-0.326, +1.046] |  |
| learned - raw | false starts / trial | -0.167 | [-0.533, +0.167] |  |
| learned - raw | RMS jerk | -108.638 | [-126.795, -91.460] | ✓ |
| reduced - raw | tracking NRMSE | -0.019 | [-0.046, +0.005] |  |
| reduced - raw | correct direction % | -4.506 | [-8.373, -1.025] | ✗ |
| reduced - raw | direction precision | -0.014 | [-0.072, +0.047] |  |
| reduced - raw | moving during cue % | -7.559 | [-11.645, -3.705] | ✗ |
| reduced - raw | wrong direction % | -3.053 | [-5.880, -0.041] | ✓ |
| reduced - raw | latency s | +0.403 | [+0.312, +0.483] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.267] |  |
| reduced - raw | RMS jerk | -106.398 | [-125.728, -88.149] | ✓ |

One subject (S043), two held-out runs, simulation only.
