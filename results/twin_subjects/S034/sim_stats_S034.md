# Fair comparison and trial-level statistics - S034 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.915 | 126.8 | -2.92 | 34.4 | 0.50 | 67.7 | 33.3 | 10.2 | 26.2 | 1.63 |
| Butterworth, Phase 5 params | 0.884 | 1.6 | -2.30 | 30.7 | 0.49 | 62.2 | 31.5 | 11.7 | 16.2 | 2.22 |
| Butterworth, re-tuned on the same sim logs | 0.891 | 0.4 | -2.20 | 23.4 | 0.41 | 58.1 | 34.6 | 11.2 | 13.8 | 1.79 |
| learned, command history only | 1.023 | 6.8 | -2.54 | 42.9 | 0.46 | 91.5 | 48.6 | 15.1 | 22.5 | 1.11 |
| learned, decoder probs only | 0.782 | 5.5 | -2.24 | 38.2 | 0.63 | 60.7 | 22.5 | 7.8 | 11.9 | 1.22 |
| learned, probs + command (deployed) | 0.820 | 7.1 | -2.51 | 38.5 | 0.59 | 65.9 | 27.5 | 11.2 | 18.2 | 1.25 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.078 | [-0.178, +0.030] |  |
| learned - reduced | correct direction % | +14.200 | [-1.538, +29.657] |  |
| learned - reduced | direction precision | +0.172 | [-0.030, +0.369] |  |
| learned - reduced | moving during cue % | +13.549 | [-0.842, +27.960] |  |
| learned - reduced | wrong direction % | -0.651 | [-11.328, +11.161] |  |
| learned - reduced | latency s | -0.484 | [-1.236, +0.313] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.667, +0.067] |  |
| learned - reduced | RMS jerk | -11.345 | [-19.593, -2.782] | ✓ |
| learned - raw | tracking NRMSE | -0.130 | [-0.232, -0.019] | ✓ |
| learned - raw | correct direction % | +5.279 | [-10.597, +20.995] |  |
| learned - raw | direction precision | +0.129 | [-0.061, +0.304] |  |
| learned - raw | moving during cue % | -3.833 | [-18.999, +11.340] |  |
| learned - raw | wrong direction % | -9.113 | [-20.207, +3.509] |  |
| learned - raw | latency s | -0.482 | [-0.998, +0.036] |  |
| learned - raw | false starts / trial | +0.067 | [-0.333, +0.467] |  |
| learned - raw | RMS jerk | -96.992 | [-114.230, -78.931] | ✓ |
| reduced - raw | tracking NRMSE | -0.052 | [-0.076, -0.028] | ✓ |
| reduced - raw | correct direction % | -8.921 | [-11.917, -6.071] | ✗ |
| reduced - raw | direction precision | -0.006 | [-0.063, +0.053] |  |
| reduced - raw | moving during cue % | -17.382 | [-22.263, -12.719] | ✗ |
| reduced - raw | wrong direction % | -8.461 | [-11.990, -4.966] | ✓ |
| reduced - raw | latency s | +0.466 | [+0.163, +0.787] | ✗ |
| reduced - raw | false starts / trial | +0.367 | [+0.133, +0.633] | ✗ |
| reduced - raw | RMS jerk | -85.647 | [-101.826, -69.532] | ✓ |

One subject (S034), two held-out runs, simulation only.
