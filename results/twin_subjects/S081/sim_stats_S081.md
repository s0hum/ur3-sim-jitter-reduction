# Fair comparison and trial-level statistics - S081 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.805 | 122.5 | -3.11 | 30.6 | 0.54 | 56.3 | 25.7 | 6.3 | 22.3 | 1.32 |
| Butterworth, Phase 5 params | 0.769 | 1.6 | -2.26 | 26.1 | 0.54 | 48.4 | 22.3 | 6.3 | 15.3 | 1.64 |
| Butterworth, re-tuned on the same sim logs | 0.769 | 1.6 | -2.26 | 26.1 | 0.54 | 48.4 | 22.3 | 6.3 | 15.3 | 1.64 |
| learned, command history only | 0.731 | 0.2 | -1.66 | 12.4 | 0.43 | 19.6 | 7.3 | 2.0 | 4.4 | 3.08 |
| learned, decoder probs only | 0.735 | 0.3 | -1.81 | 35.6 | 0.63 | 53.7 | 18.1 | 1.0 | 9.7 | 1.76 |
| learned, probs + command (deployed) | 0.755 | 0.4 | -1.88 | 34.5 | 0.61 | 55.4 | 20.9 | 2.4 | 10.4 | 1.72 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.043 | [-0.116, +0.021] |  |
| learned - reduced | correct direction % | +3.757 | [-5.616, +13.971] |  |
| learned - reduced | direction precision | -0.073 | [-0.234, +0.089] |  |
| learned - reduced | moving during cue % | +4.983 | [-6.019, +15.350] |  |
| learned - reduced | wrong direction % | +1.226 | [-8.687, +10.457] |  |
| learned - reduced | latency s | -0.168 | [-0.533, +0.198] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.500, -0.133] | ✓ |
| learned - reduced | RMS jerk | -4.729 | [-13.743, +4.443] |  |
| learned - raw | tracking NRMSE | -0.079 | [-0.155, -0.009] | ✓ |
| learned - raw | correct direction % | -1.612 | [-11.985, +9.554] |  |
| learned - raw | direction precision | -0.019 | [-0.170, +0.130] |  |
| learned - raw | moving during cue % | -7.017 | [-17.666, +3.143] |  |
| learned - raw | wrong direction % | -5.405 | [-14.998, +3.687] |  |
| learned - raw | latency s | +0.321 | [-0.083, +0.699] |  |
| learned - raw | false starts / trial | -0.233 | [-0.500, +0.000] |  |
| learned - raw | RMS jerk | -101.646 | [-113.902, -89.286] | ✓ |
| reduced - raw | tracking NRMSE | -0.036 | [-0.056, -0.015] | ✓ |
| reduced - raw | correct direction % | -5.370 | [-7.783, -2.961] | ✗ |
| reduced - raw | direction precision | +0.028 | [-0.037, +0.102] |  |
| reduced - raw | moving during cue % | -12.000 | [-14.890, -9.134] | ✗ |
| reduced - raw | wrong direction % | -6.631 | [-9.485, -3.894] | ✓ |
| reduced - raw | latency s | +0.584 | [+0.432, +0.810] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.100, +0.233] |  |
| reduced - raw | RMS jerk | -96.918 | [-110.717, -82.123] | ✓ |

One subject (S081), two held-out runs, simulation only.
