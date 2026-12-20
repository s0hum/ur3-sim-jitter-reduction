# Fair comparison and trial-level statistics - S078 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.1 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.108 | 177.2 | -2.65 | 23.2 | 0.30 | 78.2 | 55.0 | 9.3 | 39.5 | 0.56 |
| Butterworth, Phase 5 params | 0.979 | 0.5 | -2.36 | 20.2 | 0.32 | 61.7 | 41.4 | 14.1 | 15.5 | 0.89 |
| Butterworth, re-tuned on the same sim logs | 1.031 | 2.3 | -2.50 | 18.8 | 0.30 | 65.5 | 46.7 | 22.4 | 22.3 | 0.84 |
| learned, command history only | 0.711 | 2.2 | -1.49 | 0.3 | 0.35 | 0.5 | 0.2 | 2.9 | 0.0 | 1.67 |
| learned, decoder probs only | 1.215 | 7.2 | -2.58 | 20.4 | 0.21 | 96.6 | 76.2 | 7.3 | 20.8 | 0.21 |
| learned, probs + command (deployed) | 0.724 | 2.2 | -1.54 | 0.5 | 0.36 | 2.1 | 1.6 | 1.5 | 0.0 | 1.63 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.286 | [-0.377, -0.193] | ✓ |
| learned - reduced | correct direction % | -12.447 | [-20.155, -5.561] | ✗ |
| learned - reduced | direction precision | +0.009 | [-0.433, +0.472] |  |
| learned - reduced | moving during cue % | -47.229 | [-60.069, -34.479] | ✗ |
| learned - reduced | wrong direction % | -34.781 | [-47.085, -23.004] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.633 | [-0.867, -0.433] | ✓ |
| learned - reduced | RMS jerk | -14.836 | [-23.468, -6.206] | ✓ |
| learned - raw | tracking NRMSE | -0.371 | [-0.443, -0.300] | ✓ |
| learned - raw | correct direction % | -21.956 | [-30.444, -14.077] | ✗ |
| learned - raw | direction precision | -0.034 | [-0.308, +0.301] |  |
| learned - raw | moving during cue % | -74.455 | [-85.809, -61.864] | ✗ |
| learned - raw | wrong direction % | -52.499 | [-65.150, -40.016] | ✓ |
| learned - raw | latency s | -0.327 | [-1.080, +0.600] |  |
| learned - raw | false starts / trial | -0.467 | [-0.833, -0.167] | ✓ |
| learned - raw | RMS jerk | -149.285 | [-166.517, -131.036] | ✓ |
| reduced - raw | tracking NRMSE | -0.085 | [-0.176, +0.008] |  |
| reduced - raw | correct direction % | -9.509 | [-18.611, -1.035] | ✗ |
| reduced - raw | direction precision | +0.016 | [-0.132, +0.156] |  |
| reduced - raw | moving during cue % | -27.226 | [-37.354, -17.738] | ✗ |
| reduced - raw | wrong direction % | -17.717 | [-29.698, -5.437] | ✓ |
| reduced - raw | latency s | +0.338 | [-1.080, +1.702] |  |
| reduced - raw | false starts / trial | +0.167 | [-0.267, +0.567] |  |
| reduced - raw | RMS jerk | -134.448 | [-154.266, -114.055] | ✓ |

One subject (S078), two held-out runs, simulation only.
