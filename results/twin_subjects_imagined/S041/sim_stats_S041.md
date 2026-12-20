# Fair comparison and trial-level statistics - S041 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 110.9 | -2.17 | 11.6 | 0.37 | 33.8 | 22.2 | 8.1 | 15.6 | 1.12 |
| Butterworth, Phase 5 params | 0.860 | 1.4 | -2.02 | 9.3 | 0.34 | 30.3 | 21.0 | 13.3 | 11.1 | 1.67 |
| Butterworth, re-tuned on the same sim logs | 0.873 | 0.8 | -2.02 | 7.7 | 0.27 | 31.5 | 23.8 | 13.3 | 9.6 | 2.23 |
| learned, command history only | 0.779 | 0.2 | -1.82 | 6.7 | 0.32 | 17.3 | 10.7 | 4.7 | 0.0 | 0.77 |
| learned, decoder probs only | 1.164 | 0.1 | -2.25 | 19.3 | 0.23 | 86.3 | 67.0 | 2.8 | 0.2 | 0.00 |
| learned, probs + command (deployed) | 1.106 | 0.2 | -2.30 | 14.6 | 0.22 | 73.3 | 58.7 | 4.3 | 0.5 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.131 | [-0.188, -0.078] | ✓ |
| learned - reduced | correct direction % | -7.035 | [-12.651, -2.415] | ✗ |
| learned - reduced | direction precision | +0.137 | [-0.145, +0.556] |  |
| learned - reduced | moving during cue % | -25.816 | [-39.087, -14.151] | ✗ |
| learned - reduced | wrong direction % | -18.781 | [-29.721, -9.433] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.367 | [-0.633, -0.100] | ✓ |
| learned - reduced | RMS jerk | -14.518 | [-21.420, -7.911] | ✓ |
| learned - raw | tracking NRMSE | -0.146 | [-0.191, -0.102] | ✓ |
| learned - raw | correct direction % | -11.444 | [-19.438, -4.634] | ✗ |
| learned - raw | direction precision | -0.051 | [-0.463, +0.308] |  |
| learned - raw | moving during cue % | -32.397 | [-45.449, -20.058] | ✗ |
| learned - raw | wrong direction % | -20.953 | [-31.430, -11.436] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.367 | [-0.601, -0.100] | ✓ |
| learned - raw | RMS jerk | -82.997 | [-101.641, -64.370] | ✓ |
| reduced - raw | tracking NRMSE | -0.015 | [-0.062, +0.038] |  |
| reduced - raw | correct direction % | -4.409 | [-8.696, -0.183] | ✗ |
| reduced - raw | direction precision | -0.071 | [-0.139, -0.005] | ✗ |
| reduced - raw | moving during cue % | -6.581 | [-12.284, -0.969] | ✗ |
| reduced - raw | wrong direction % | -2.172 | [-7.398, +2.753] |  |
| reduced - raw | latency s | +1.469 | [+1.060, +2.114] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.300, +0.300] |  |
| reduced - raw | RMS jerk | -68.479 | [-87.481, -51.235] | ✓ |

One subject (S041), two held-out runs, simulation only.
