# Fair comparison and trial-level statistics - S047 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.093 | 181.4 | -3.10 | 20.9 | 0.25 | 78.3 | 57.5 | 10.2 | 41.0 | 1.24 |
| Butterworth, Phase 5 params | 0.967 | 0.5 | -2.19 | 16.1 | 0.25 | 62.0 | 45.9 | 17.1 | 18.2 | 2.33 |
| Butterworth, re-tuned on the same sim logs | 0.967 | 0.5 | -2.19 | 16.1 | 0.25 | 62.0 | 45.9 | 17.1 | 18.2 | 2.33 |
| learned, command history only | 1.085 | 11.1 | -2.55 | 20.7 | 0.27 | 77.8 | 57.1 | 23.4 | 47.8 | 0.80 |
| learned, decoder probs only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.724 | 1.5 | -1.55 | 0.0 | 0.00 | 1.5 | 1.5 | 1.5 | 0.2 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.288 | [-0.358, -0.215] | ✓ |
| learned - reduced | correct direction % | -8.426 | [-16.824, -2.172] | ✗ |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -52.366 | [-64.997, -39.307] | ✗ |
| learned - reduced | wrong direction % | -43.940 | [-56.995, -30.853] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.467 | [-0.700, -0.267] | ✓ |
| learned - reduced | RMS jerk | -11.244 | [-18.461, -4.970] | ✓ |
| learned - raw | tracking NRMSE | -0.367 | [-0.421, -0.313] | ✓ |
| learned - raw | correct direction % | -20.895 | [-29.564, -13.012] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -77.143 | [-86.733, -66.710] | ✗ |
| learned - raw | wrong direction % | -56.248 | [-66.594, -45.707] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.600 | [-0.933, -0.300] | ✓ |
| learned - raw | RMS jerk | -162.373 | [-175.614, -149.195] | ✓ |
| reduced - raw | tracking NRMSE | -0.080 | [-0.154, +0.000] |  |
| reduced - raw | correct direction % | -12.469 | [-20.306, -5.087] | ✗ |
| reduced - raw | direction precision | -0.112 | [-0.233, +0.019] |  |
| reduced - raw | moving during cue % | -24.777 | [-38.389, -10.241] | ✗ |
| reduced - raw | wrong direction % | -12.307 | [-26.368, +2.807] |  |
| reduced - raw | latency s | +0.710 | [-0.597, +2.027] |  |
| reduced - raw | false starts / trial | -0.133 | [-0.567, +0.300] |  |
| reduced - raw | RMS jerk | -151.129 | [-165.673, -136.294] | ✓ |

One subject (S047), two held-out runs, simulation only.
