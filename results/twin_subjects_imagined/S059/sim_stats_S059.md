# Fair comparison and trial-level statistics - S059 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 135.1 | -2.94 | 12.4 | 0.27 | 48.5 | 36.1 | 9.3 | 22.5 | 0.75 |
| Butterworth, Phase 5 params | 0.932 | 1.8 | -2.51 | 11.1 | 0.29 | 39.2 | 28.1 | 15.6 | 16.5 | 0.73 |
| Butterworth, re-tuned on the same sim logs | 0.920 | 0.9 | -2.51 | 11.6 | 0.30 | 38.0 | 26.4 | 17.1 | 15.3 | 1.22 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.717 | 2.2 | -2.03 | 0.0 | 0.00 | 1.4 | 1.4 | 0.5 | 0.5 | nan |
| learned, probs + command (deployed) | 0.736 | 2.3 | -2.45 | 2.6 | 0.35 | 7.9 | 5.3 | 1.5 | 0.7 | 1.60 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.197 | [-0.260, -0.134] | ✓ |
| learned - reduced | correct direction % | -10.223 | [-18.591, -3.825] | ✗ |
| learned - reduced | direction precision | -0.157 | [-0.720, +0.250] |  |
| learned - reduced | moving during cue % | -34.229 | [-43.932, -24.997] | ✗ |
| learned - reduced | wrong direction % | -24.006 | [-32.437, -15.963] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.800 | [-1.033, -0.567] | ✓ |
| learned - reduced | RMS jerk | -24.241 | [-31.371, -17.123] | ✓ |
| learned - raw | tracking NRMSE | -0.265 | [-0.323, -0.206] | ✓ |
| learned - raw | correct direction % | -12.406 | [-20.789, -5.503] | ✗ |
| learned - raw | direction precision | -0.106 | [-0.318, +0.000] |  |
| learned - raw | moving during cue % | -47.793 | [-56.940, -38.840] | ✗ |
| learned - raw | wrong direction % | -35.387 | [-44.577, -26.416] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.567 | [-0.767, -0.367] | ✓ |
| learned - raw | RMS jerk | -120.423 | [-133.472, -107.767] | ✓ |
| reduced - raw | tracking NRMSE | -0.068 | [-0.098, -0.035] | ✓ |
| reduced - raw | correct direction % | -2.184 | [-5.587, +1.319] |  |
| reduced - raw | direction precision | +0.006 | [-0.082, +0.103] |  |
| reduced - raw | moving during cue % | -13.564 | [-20.577, -6.800] | ✗ |
| reduced - raw | wrong direction % | -11.381 | [-17.888, -5.295] | ✓ |
| reduced - raw | latency s | +0.600 | [+0.280, +0.903] | ✗ |
| reduced - raw | false starts / trial | +0.233 | [-0.100, +0.567] |  |
| reduced - raw | RMS jerk | -96.182 | [-111.991, -81.150] | ✓ |

One subject (S059), two held-out runs, simulation only.
