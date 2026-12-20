# Fair comparison and trial-level statistics - S019 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.970 | 139.1 | -2.55 | 11.8 | 0.30 | 49.6 | 37.8 | 5.9 | 22.3 | 1.50 |
| Butterworth, Phase 5 params | 0.897 | 1.1 | -2.18 | 9.3 | 0.32 | 36.9 | 27.6 | 12.7 | 10.7 | 0.48 |
| Butterworth, re-tuned on the same sim logs | 0.897 | 1.1 | -2.18 | 9.3 | 0.32 | 36.9 | 27.6 | 12.7 | 10.7 | 0.48 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 1.125 | 4.8 | -2.73 | 13.7 | 0.18 | 63.0 | 49.3 | 10.2 | 6.5 | 0.00 |
| learned, probs + command (deployed) | 1.124 | 4.3 | -2.83 | 15.1 | 0.19 | 65.2 | 50.1 | 9.3 | 5.6 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.026 | [-0.112, +0.068] |  |
| learned - reduced | correct direction % | -5.271 | [-13.075, +0.368] |  |
| learned - reduced | direction precision | -0.152 | [-0.362, +0.036] |  |
| learned - reduced | moving during cue % | -18.846 | [-34.393, -3.842] | ✗ |
| learned - reduced | wrong direction % | -13.575 | [-28.573, +0.995] |  |
| learned - reduced | latency s | -0.448 | [-1.128, +0.000] |  |
| learned - reduced | false starts / trial | +0.267 | [-0.100, +0.667] |  |
| learned - reduced | RMS jerk | -4.701 | [-13.194, +3.723] |  |
| learned - raw | tracking NRMSE | -0.093 | [-0.179, -0.003] | ✓ |
| learned - raw | correct direction % | -7.671 | [-15.954, -0.673] | ✗ |
| learned - raw | direction precision | -0.102 | [-0.250, +0.020] |  |
| learned - raw | moving during cue % | -30.570 | [-49.251, -11.532] | ✗ |
| learned - raw | wrong direction % | -22.899 | [-39.617, -6.376] | ✓ |
| learned - raw | latency s | -0.800 | [-2.204, +0.680] |  |
| learned - raw | false starts / trial | +0.567 | [+0.067, +1.100] | ✗ |
| learned - raw | RMS jerk | -95.601 | [-118.066, -72.383] | ✓ |
| reduced - raw | tracking NRMSE | -0.067 | [-0.106, -0.029] | ✓ |
| reduced - raw | correct direction % | -2.400 | [-7.850, +2.814] |  |
| reduced - raw | direction precision | +0.009 | [-0.129, +0.115] |  |
| reduced - raw | moving during cue % | -11.724 | [-22.138, -1.345] | ✗ |
| reduced - raw | wrong direction % | -9.323 | [-18.131, -0.544] | ✓ |
| reduced - raw | latency s | +0.423 | [-0.767, +1.477] |  |
| reduced - raw | false starts / trial | +0.300 | [-0.067, +0.667] |  |
| reduced - raw | RMS jerk | -90.900 | [-115.545, -66.389] | ✓ |

One subject (S019), two held-out runs, simulation only.
