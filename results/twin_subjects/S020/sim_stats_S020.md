# Fair comparison and trial-level statistics - S020 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.901 | 126.3 | -2.93 | 14.3 | 0.39 | 41.6 | 27.3 | 7.8 | 20.4 | 1.06 |
| Butterworth, Phase 5 params | 0.788 | 0.4 | -2.52 | 15.5 | 0.51 | 32.8 | 17.3 | 9.3 | 9.7 | 1.03 |
| Butterworth, re-tuned on the same sim logs | 0.818 | 0.9 | -2.23 | 16.2 | 0.49 | 36.1 | 19.9 | 10.2 | 12.4 | 1.46 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.941 | 0.2 | -2.17 | 16.1 | 0.23 | 45.3 | 29.2 | 4.9 | 1.9 | 0.00 |
| learned, probs + command (deployed) | 0.952 | 0.3 | -2.27 | 14.2 | 0.23 | 45.8 | 31.6 | 5.9 | 5.6 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.009 | [-0.079, +0.090] |  |
| learned - reduced | correct direction % | -4.620 | [-17.630, +8.054] |  |
| learned - reduced | direction precision | -0.063 | [-0.583, +0.456] |  |
| learned - reduced | moving during cue % | -5.229 | [-18.348, +8.340] |  |
| learned - reduced | wrong direction % | -0.610 | [-12.465, +11.137] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.333, +0.233] |  |
| learned - reduced | RMS jerk | -2.482 | [-9.526, +4.595] |  |
| learned - raw | tracking NRMSE | -0.102 | [-0.190, -0.006] | ✓ |
| learned - raw | correct direction % | -5.274 | [-16.017, +5.541] |  |
| learned - raw | direction precision | -0.063 | [-0.424, +0.310] |  |
| learned - raw | moving during cue % | -21.215 | [-35.323, -6.200] | ✗ |
| learned - raw | wrong direction % | -15.941 | [-28.065, -3.602] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.133 | [-0.433, +0.167] |  |
| learned - raw | RMS jerk | -91.425 | [-113.939, -67.958] | ✓ |
| reduced - raw | tracking NRMSE | -0.111 | [-0.182, -0.038] | ✓ |
| reduced - raw | correct direction % | -0.654 | [-7.300, +6.999] |  |
| reduced - raw | direction precision | +0.122 | [-0.002, +0.273] |  |
| reduced - raw | moving during cue % | -15.986 | [-25.145, -7.383] | ✗ |
| reduced - raw | wrong direction % | -15.332 | [-23.915, -7.504] | ✓ |
| reduced - raw | latency s | +0.735 | [-0.297, +1.640] |  |
| reduced - raw | false starts / trial | -0.100 | [-0.367, +0.167] |  |
| reduced - raw | RMS jerk | -88.943 | [-111.612, -66.296] | ✓ |

One subject (S020), two held-out runs, simulation only.
