# Fair comparison and trial-level statistics - S075 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.958 | 120.1 | -2.50 | 15.7 | 0.31 | 50.2 | 34.5 | 11.2 | 22.1 | 1.62 |
| Butterworth, Phase 5 params | 0.918 | 1.6 | -2.14 | 13.6 | 0.30 | 45.9 | 32.3 | 11.7 | 15.5 | 1.30 |
| Butterworth, re-tuned on the same sim logs | 0.904 | 0.9 | -2.17 | 13.2 | 0.30 | 44.3 | 31.1 | 12.7 | 15.0 | 1.40 |
| learned, command history only | 0.791 | 0.6 | -2.09 | 4.0 | 0.30 | 17.7 | 13.7 | 4.9 | 4.1 | 2.86 |
| learned, decoder probs only | 0.876 | 0.6 | -2.16 | 22.0 | 0.44 | 52.7 | 30.7 | 9.3 | 9.9 | 2.07 |
| learned, probs + command (deployed) | 0.899 | 0.8 | -2.09 | 20.0 | 0.38 | 59.3 | 39.3 | 13.2 | 14.1 | 2.01 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.041 | [-0.128, +0.049] |  |
| learned - reduced | correct direction % | +4.742 | [-5.227, +15.792] |  |
| learned - reduced | direction precision | +0.046 | [-0.178, +0.277] |  |
| learned - reduced | moving during cue % | +7.587 | [-4.489, +20.580] |  |
| learned - reduced | wrong direction % | +2.845 | [-9.770, +15.886] |  |
| learned - reduced | latency s | +0.400 | [+0.176, +0.640] | ✗ |
| learned - reduced | false starts / trial | -0.267 | [-0.700, +0.134] |  |
| learned - reduced | RMS jerk | -8.436 | [-18.633, +1.497] |  |
| learned - raw | tracking NRMSE | -0.085 | [-0.176, +0.005] |  |
| learned - raw | correct direction % | +0.489 | [-10.508, +12.402] |  |
| learned - raw | direction precision | +0.001 | [-0.221, +0.221] |  |
| learned - raw | moving during cue % | -0.880 | [-14.866, +13.580] |  |
| learned - raw | wrong direction % | -1.369 | [-14.877, +12.566] |  |
| learned - raw | latency s | +0.454 | [+0.071, +0.820] | ✗ |
| learned - raw | false starts / trial | +0.100 | [-0.400, +0.600] |  |
| learned - raw | RMS jerk | -87.512 | [-108.707, -65.905] | ✓ |
| reduced - raw | tracking NRMSE | -0.045 | [-0.061, -0.029] | ✓ |
| reduced - raw | correct direction % | -4.253 | [-6.985, -1.805] | ✗ |
| reduced - raw | direction precision | -0.044 | [-0.082, -0.010] | ✗ |
| reduced - raw | moving during cue % | -8.468 | [-12.951, -4.409] | ✗ |
| reduced - raw | wrong direction % | -4.214 | [-6.639, -1.857] | ✓ |
| reduced - raw | latency s | +0.560 | [+0.276, +0.904] | ✗ |
| reduced - raw | false starts / trial | +0.367 | [+0.033, +0.733] | ✗ |
| reduced - raw | RMS jerk | -79.076 | [-96.775, -61.116] | ✓ |

One subject (S075), two held-out runs, simulation only.
