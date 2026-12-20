# Fair comparison and trial-level statistics - S024 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.777 | 120.6 | -2.69 | 42.7 | 0.72 | 59.2 | 16.5 | 8.3 | 18.4 | 1.37 |
| Butterworth, Phase 5 params | 0.751 | 2.7 | -2.26 | 38.9 | 0.74 | 52.7 | 13.8 | 14.1 | 15.0 | 1.61 |
| Butterworth, re-tuned on the same sim logs | 0.723 | 0.9 | -1.96 | 35.3 | 0.75 | 46.8 | 11.5 | 9.3 | 10.9 | 1.95 |
| learned, command history only | 0.718 | 0.7 | -1.88 | 33.2 | 0.77 | 42.8 | 9.7 | 6.3 | 9.7 | 2.21 |
| learned, decoder probs only | 0.758 | 0.8 | -2.14 | 50.7 | 0.84 | 61.6 | 10.9 | 9.8 | 8.2 | 2.10 |
| learned, probs + command (deployed) | 0.662 | 0.8 | -2.13 | 51.8 | 0.91 | 57.2 | 5.4 | 8.8 | 8.2 | 2.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.061 | [-0.106, -0.019] | ✓ |
| learned - reduced | correct direction % | +4.112 | [-1.935, +10.854] |  |
| learned - reduced | direction precision | +0.101 | [+0.032, +0.182] | ✓ |
| learned - reduced | moving during cue % | -2.268 | [-8.702, +4.931] |  |
| learned - reduced | wrong direction % | -6.379 | [-10.745, -2.426] | ✓ |
| learned - reduced | latency s | -0.038 | [-0.338, +0.217] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.233, +0.233] |  |
| learned - reduced | RMS jerk | -8.058 | [-15.245, -1.078] | ✓ |
| learned - raw | tracking NRMSE | -0.088 | [-0.136, -0.041] | ✓ |
| learned - raw | correct direction % | +0.196 | [-6.354, +7.151] |  |
| learned - raw | direction precision | +0.129 | [+0.051, +0.213] | ✓ |
| learned - raw | moving during cue % | -10.435 | [-18.200, -1.955] | ✗ |
| learned - raw | wrong direction % | -10.631 | [-16.022, -5.546] | ✓ |
| learned - raw | latency s | +0.428 | [+0.181, +0.678] | ✗ |
| learned - raw | false starts / trial | +0.067 | [-0.233, +0.333] |  |
| learned - raw | RMS jerk | -88.869 | [-107.496, -68.738] | ✓ |
| reduced - raw | tracking NRMSE | -0.027 | [-0.053, -0.001] | ✓ |
| reduced - raw | correct direction % | -3.916 | [-6.588, -0.935] | ✗ |
| reduced - raw | direction precision | +0.018 | [-0.027, +0.067] |  |
| reduced - raw | moving during cue % | -8.168 | [-11.565, -4.791] | ✗ |
| reduced - raw | wrong direction % | -4.252 | [-6.985, -1.608] | ✓ |
| reduced - raw | latency s | +0.458 | [+0.217, +0.725] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.267, +0.367] |  |
| reduced - raw | RMS jerk | -80.810 | [-96.992, -63.803] | ✓ |

One subject (S024), two held-out runs, simulation only.
