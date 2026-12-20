# Fair comparison and trial-level statistics - S038 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 116.8 | -3.11 | 4.1 | 0.17 | 41.4 | 37.3 | 11.7 | 14.8 | 1.24 |
| Butterworth, Phase 5 params | 0.911 | 2.6 | -2.29 | 3.8 | 0.17 | 37.6 | 33.8 | 15.6 | 12.4 | 1.58 |
| Butterworth, re-tuned on the same sim logs | 0.896 | 0.8 | -2.94 | 3.7 | 0.17 | 34.5 | 30.9 | 12.2 | 9.7 | 1.28 |
| learned, command history only | 0.709 | 0.1 | -1.92 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.726 | 0.1 | -2.27 | 0.0 | 0.00 | 3.4 | 3.4 | 1.5 | 0.0 | nan |
| learned, probs + command (deployed) | 0.761 | 0.2 | -1.78 | 0.0 | 0.00 | 4.8 | 4.8 | 3.4 | 0.0 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.143 | [-0.205, -0.082] | ✓ |
| learned - reduced | correct direction % | -1.483 | [-4.433, +0.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -25.781 | [-38.307, -14.573] | ✗ |
| learned - reduced | wrong direction % | -24.298 | [-36.881, -13.209] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.567, -0.067] | ✓ |
| learned - reduced | RMS jerk | -16.535 | [-24.987, -8.656] | ✓ |
| learned - raw | tracking NRMSE | -0.205 | [-0.264, -0.145] | ✓ |
| learned - raw | correct direction % | -4.093 | [-8.930, -0.433] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -40.112 | [-52.336, -27.972] | ✗ |
| learned - raw | wrong direction % | -36.018 | [-48.690, -24.006] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.667 | [-1.033, -0.333] | ✓ |
| learned - raw | RMS jerk | -100.295 | [-117.025, -83.521] | ✓ |
| reduced - raw | tracking NRMSE | -0.062 | [-0.115, -0.010] | ✓ |
| reduced - raw | correct direction % | -2.610 | [-8.093, +2.517] |  |
| reduced - raw | direction precision | +0.000 | [+0.000, +0.000] |  |
| reduced - raw | moving during cue % | -14.331 | [-27.749, +0.068] |  |
| reduced - raw | wrong direction % | -11.721 | [-23.783, +0.999] |  |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.367 | [-0.833, +0.100] |  |
| reduced - raw | RMS jerk | -83.760 | [-100.954, -66.544] | ✓ |

One subject (S038), two held-out runs, simulation only.
