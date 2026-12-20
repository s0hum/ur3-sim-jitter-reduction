# Fair comparison and trial-level statistics - S090 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.052 | 149.1 | -3.10 | 14.4 | 0.20 | 62.9 | 48.5 | 12.7 | 26.7 | 1.88 |
| Butterworth, Phase 5 params | 0.988 | 1.9 | -2.68 | 12.3 | 0.20 | 52.4 | 40.1 | 15.6 | 16.7 | 0.06 |
| Butterworth, re-tuned on the same sim logs | 0.999 | 1.5 | -2.29 | 14.1 | 0.22 | 56.3 | 42.2 | 15.1 | 16.7 | 0.00 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.727 | 1.6 | -1.58 | 0.9 | 0.31 | 2.8 | 1.9 | 2.0 | 0.5 | 0.12 |
| learned, probs + command (deployed) | 0.732 | 2.1 | -1.64 | 1.3 | 0.29 | 4.3 | 3.1 | 2.9 | 1.5 | 0.60 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.199 | [-0.284, -0.112] | ✓ |
| learned - reduced | correct direction % | -12.407 | [-21.050, -4.697] | ✗ |
| learned - reduced | direction precision | -0.379 | [-0.764, +0.006] |  |
| learned - reduced | moving during cue % | -39.048 | [-51.763, -26.417] | ✗ |
| learned - reduced | wrong direction % | -26.641 | [-39.392, -14.375] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.567 | [-0.800, -0.333] | ✓ |
| learned - reduced | RMS jerk | -17.418 | [-24.642, -10.476] | ✓ |
| learned - raw | tracking NRMSE | -0.311 | [-0.376, -0.243] | ✓ |
| learned - raw | correct direction % | -13.424 | [-20.072, -7.286] | ✗ |
| learned - raw | direction precision | -0.235 | [-0.393, +0.012] |  |
| learned - raw | moving during cue % | -57.730 | [-67.547, -47.514] | ✗ |
| learned - raw | wrong direction % | -44.306 | [-55.176, -33.450] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.700 | [-1.100, -0.333] | ✓ |
| learned - raw | RMS jerk | -127.431 | [-144.300, -110.698] | ✓ |
| reduced - raw | tracking NRMSE | -0.113 | [-0.155, -0.070] | ✓ |
| reduced - raw | correct direction % | -1.017 | [-6.524, +4.691] |  |
| reduced - raw | direction precision | +0.049 | [-0.020, +0.127] |  |
| reduced - raw | moving during cue % | -18.681 | [-28.362, -8.707] | ✗ |
| reduced - raw | wrong direction % | -17.665 | [-25.493, -9.962] | ✓ |
| reduced - raw | latency s | -0.003 | [-1.137, +0.802] |  |
| reduced - raw | false starts / trial | -0.133 | [-0.600, +0.300] |  |
| reduced - raw | RMS jerk | -110.013 | [-128.357, -91.361] | ✓ |

One subject (S090), two held-out runs, simulation only.
