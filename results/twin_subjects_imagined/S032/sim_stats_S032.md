# Fair comparison and trial-level statistics - S032 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.811 | 111.1 | -2.76 | 11.9 | 0.26 | 45.6 | 33.8 | 3.7 | 18.4 | 1.56 |
| Butterworth, Phase 5 params | 0.795 | 1.7 | -2.13 | 9.5 | 0.26 | 36.7 | 27.3 | 3.7 | 8.6 | 1.70 |
| Butterworth, re-tuned on the same sim logs | 0.774 | 1.5 | -2.06 | 9.1 | 0.26 | 34.8 | 25.7 | 3.7 | 9.3 | 1.50 |
| learned, command history only | 0.774 | 0.7 | -1.87 | 7.5 | 0.25 | 30.0 | 22.5 | 3.7 | 5.7 | 1.86 |
| learned, decoder probs only | 0.818 | 0.8 | -1.95 | 16.2 | 0.30 | 52.5 | 36.3 | 3.7 | 6.4 | 1.68 |
| learned, probs + command (deployed) | 0.804 | 0.7 | -2.01 | 13.1 | 0.32 | 40.9 | 27.8 | 5.6 | 6.9 | 1.94 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.028 | [-0.049, -0.007] | ✓ |
| learned - reduced | correct direction % | -1.940 | [-4.945, +0.785] |  |
| learned - reduced | direction precision | +0.040 | [-0.058, +0.152] |  |
| learned - reduced | moving during cue % | -7.206 | [-12.423, -2.160] | ✗ |
| learned - reduced | wrong direction % | -5.265 | [-9.241, -1.658] | ✓ |
| learned - reduced | latency s | +0.131 | [-0.003, +0.326] |  |
| learned - reduced | false starts / trial | -0.100 | [-0.300, +0.067] |  |
| learned - reduced | RMS jerk | -5.838 | [-11.687, -0.533] | ✓ |
| learned - raw | tracking NRMSE | -0.043 | [-0.068, -0.018] | ✓ |
| learned - raw | correct direction % | -5.768 | [-9.899, -1.899] | ✗ |
| learned - raw | direction precision | +0.044 | [-0.059, +0.158] |  |
| learned - raw | moving during cue % | -20.280 | [-26.679, -13.885] | ✗ |
| learned - raw | wrong direction % | -14.511 | [-19.880, -9.526] | ✓ |
| learned - raw | latency s | +0.609 | [+0.463, +0.817] | ✗ |
| learned - raw | false starts / trial | +0.000 | [-0.133, +0.133] |  |
| learned - raw | RMS jerk | -85.805 | [-100.878, -70.484] | ✓ |
| reduced - raw | tracking NRMSE | -0.014 | [-0.031, +0.003] |  |
| reduced - raw | correct direction % | -3.828 | [-5.913, -1.914] | ✗ |
| reduced - raw | direction precision | -0.018 | [-0.076, +0.040] |  |
| reduced - raw | moving during cue % | -13.074 | [-17.079, -9.333] | ✗ |
| reduced - raw | wrong direction % | -9.246 | [-13.233, -5.510] | ✓ |
| reduced - raw | latency s | +0.798 | [+0.520, +1.353] | ✗ |
| reduced - raw | false starts / trial | +0.100 | [-0.067, +0.300] |  |
| reduced - raw | RMS jerk | -79.967 | [-93.873, -65.645] | ✓ |

One subject (S032), two held-out runs, simulation only.
