# Fair comparison and trial-level statistics - S072 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 103.3 | -2.50 | 39.3 | 0.52 | 77.5 | 38.1 | 7.2 | 17.6 | 0.88 |
| Butterworth, Phase 5 params | 0.868 | 0.8 | -2.13 | 35.8 | 0.48 | 74.8 | 39.0 | 11.1 | 15.7 | 1.15 |
| Butterworth, re-tuned on the same sim logs | 0.850 | 0.4 | -2.06 | 33.6 | 0.46 | 72.1 | 38.5 | 8.7 | 13.8 | 1.26 |
| learned, command history only | 0.797 | 0.3 | -1.97 | 26.0 | 0.45 | 57.8 | 31.8 | 7.7 | 11.3 | 1.68 |
| learned, decoder probs only | 0.848 | 0.3 | -2.16 | 34.8 | 0.58 | 61.1 | 26.3 | 5.2 | 9.4 | 1.58 |
| learned, probs + command (deployed) | 0.821 | 0.3 | -2.05 | 36.2 | 0.59 | 63.4 | 27.2 | 5.7 | 10.6 | 1.73 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.089 | [-0.142, -0.038] | ✓ |
| learned - reduced | correct direction % | -4.656 | [-10.477, +1.311] |  |
| learned - reduced | direction precision | +0.028 | [-0.012, +0.073] |  |
| learned - reduced | moving during cue % | -16.301 | [-27.671, -5.253] | ✗ |
| learned - reduced | wrong direction % | -11.645 | [-20.326, -3.738] | ✓ |
| learned - reduced | latency s | +0.792 | [+0.634, +0.948] | ✗ |
| learned - reduced | false starts / trial | -0.533 | [-0.833, -0.300] | ✓ |
| learned - reduced | RMS jerk | -7.688 | [-15.281, -0.216] | ✓ |
| learned - raw | tracking NRMSE | -0.127 | [-0.193, -0.056] | ✓ |
| learned - raw | correct direction % | -11.671 | [-19.222, -3.833] | ✗ |
| learned - raw | direction precision | +0.008 | [-0.038, +0.056] |  |
| learned - raw | moving during cue % | -25.907 | [-38.741, -13.218] | ✗ |
| learned - raw | wrong direction % | -14.236 | [-23.557, -5.704] | ✓ |
| learned - raw | latency s | +1.232 | [+1.006, +1.449] | ✗ |
| learned - raw | false starts / trial | -0.233 | [-0.467, +0.000] |  |
| learned - raw | RMS jerk | -71.742 | [-85.470, -58.425] | ✓ |
| reduced - raw | tracking NRMSE | -0.037 | [-0.067, -0.006] | ✓ |
| reduced - raw | correct direction % | -7.015 | [-10.355, -3.577] | ✗ |
| reduced - raw | direction precision | -0.029 | [-0.054, -0.002] | ✗ |
| reduced - raw | moving during cue % | -9.606 | [-13.812, -5.433] | ✗ |
| reduced - raw | wrong direction % | -2.591 | [-5.441, +0.115] |  |
| reduced - raw | latency s | +0.541 | [+0.414, +0.661] | ✗ |
| reduced - raw | false starts / trial | +0.300 | [+0.000, +0.633] |  |
| reduced - raw | RMS jerk | -64.054 | [-75.872, -52.742] | ✓ |

One subject (S072), two held-out runs, simulation only.
