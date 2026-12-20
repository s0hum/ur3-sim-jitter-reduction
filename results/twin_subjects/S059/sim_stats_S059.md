# Fair comparison and trial-level statistics - S059 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.959 | 141.4 | -3.34 | 15.5 | 0.31 | 50.4 | 34.9 | 9.8 | 21.6 | 1.50 |
| Butterworth, Phase 5 params | 0.907 | 1.8 | -2.18 | 11.6 | 0.30 | 38.0 | 26.4 | 12.2 | 13.6 | 1.33 |
| Butterworth, re-tuned on the same sim logs | 0.935 | 1.4 | -2.03 | 10.7 | 0.28 | 37.9 | 27.2 | 12.2 | 13.1 | 1.05 |
| learned, command history only | 0.711 | 0.1 | -3.84 | 0.0 | nan | 0.0 | 0.0 | 0.5 | 0.0 | nan |
| learned, decoder probs only | 0.788 | 0.2 | -1.67 | 7.9 | 0.33 | 25.0 | 17.1 | 2.9 | 1.9 | 0.95 |
| learned, probs + command (deployed) | 0.898 | 0.4 | -1.90 | 6.2 | 0.15 | 38.1 | 31.9 | 7.3 | 5.8 | 1.41 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.026 | [-0.104, +0.052] |  |
| learned - reduced | correct direction % | -7.679 | [-14.689, -0.907] | ✗ |
| learned - reduced | direction precision | -0.081 | [-0.319, +0.159] |  |
| learned - reduced | moving during cue % | -5.609 | [-18.291, +7.800] |  |
| learned - reduced | wrong direction % | +2.070 | [-8.714, +13.745] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.133 | [-0.500, +0.200] |  |
| learned - reduced | RMS jerk | -2.180 | [-9.700, +5.292] |  |
| learned - raw | tracking NRMSE | -0.073 | [-0.153, +0.008] |  |
| learned - raw | correct direction % | -11.721 | [-19.826, -3.978] | ✗ |
| learned - raw | direction precision | -0.100 | [-0.312, +0.113] |  |
| learned - raw | moving during cue % | -19.236 | [-33.087, -4.439] | ✗ |
| learned - raw | wrong direction % | -7.514 | [-19.723, +5.487] |  |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.133 | [-0.467, +0.200] |  |
| learned - raw | RMS jerk | -121.750 | [-135.513, -108.396] | ✓ |
| reduced - raw | tracking NRMSE | -0.047 | [-0.067, -0.027] | ✓ |
| reduced - raw | correct direction % | -4.043 | [-6.349, -2.011] | ✗ |
| reduced - raw | direction precision | -0.024 | [-0.066, +0.012] |  |
| reduced - raw | moving during cue % | -13.627 | [-16.780, -10.233] | ✗ |
| reduced - raw | wrong direction % | -9.584 | [-12.717, -6.409] | ✓ |
| reduced - raw | latency s | +0.447 | [+0.088, +0.853] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.367, +0.400] |  |
| reduced - raw | RMS jerk | -119.570 | [-132.955, -106.589] | ✓ |

One subject (S059), two held-out runs, simulation only.
