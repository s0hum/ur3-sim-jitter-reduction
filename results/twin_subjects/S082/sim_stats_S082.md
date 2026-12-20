# Fair comparison and trial-level statistics - S082 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.803 | 82.7 | -2.10 | 3.4 | 0.22 | 13.7 | 10.3 | 4.9 | 8.5 | 2.50 |
| Butterworth, Phase 5 params | 0.779 | 1.1 | -1.80 | 2.5 | 0.23 | 10.7 | 8.2 | 4.9 | 5.6 | 1.98 |
| Butterworth, re-tuned on the same sim logs | 0.770 | 0.6 | -1.82 | 2.8 | 0.28 | 9.8 | 7.0 | 4.9 | 5.1 | 1.95 |
| learned, command history only | 0.715 | 1.5 | -1.48 | 0.0 | 0.00 | 0.7 | 0.7 | 0.5 | 0.5 | nan |
| learned, decoder probs only | 1.199 | 2.0 | -2.43 | 23.1 | 0.25 | 93.6 | 70.5 | 2.9 | 1.0 | 0.00 |
| learned, probs + command (deployed) | 1.193 | 2.5 | -2.42 | 23.1 | 0.25 | 92.6 | 69.5 | 3.4 | 1.5 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.022 | [-0.045, -0.005] | ✓ |
| learned - reduced | correct direction % | -0.503 | [-1.509, +0.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -5.543 | [-12.494, -0.598] | ✗ |
| learned - reduced | wrong direction % | -5.040 | [-11.699, -0.598] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.267, +0.033] |  |
| learned - reduced | RMS jerk | -4.991 | [-10.460, -0.724] | ✓ |
| learned - raw | tracking NRMSE | -0.058 | [-0.093, -0.027] | ✓ |
| learned - raw | correct direction % | -3.383 | [-5.853, -1.183] | ✗ |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -12.354 | [-21.102, -4.914] | ✗ |
| learned - raw | wrong direction % | -8.972 | [-17.242, -2.700] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.200 | [-0.467, +0.000] |  |
| learned - raw | RMS jerk | -44.798 | [-64.669, -26.440] | ✓ |
| reduced - raw | tracking NRMSE | -0.036 | [-0.058, -0.017] | ✓ |
| reduced - raw | correct direction % | -2.880 | [-5.350, -0.709] | ✗ |
| reduced - raw | direction precision | -0.074 | [-0.192, +0.029] |  |
| reduced - raw | moving during cue % | -6.812 | [-11.295, -2.805] | ✗ |
| reduced - raw | wrong direction % | -3.932 | [-6.805, -1.487] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.100 | [-0.367, +0.100] |  |
| reduced - raw | RMS jerk | -39.807 | [-58.591, -22.816] | ✓ |

One subject (S082), two held-out runs, simulation only.
