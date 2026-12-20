# Fair comparison and trial-level statistics - S058 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.967 | 134.9 | -2.52 | 21.9 | 0.34 | 53.8 | 31.9 | 8.3 | 23.3 | 0.99 |
| Butterworth, Phase 5 params | 0.874 | 0.4 | -1.98 | 16.1 | 0.34 | 38.3 | 22.1 | 11.2 | 11.2 | 2.02 |
| Butterworth, re-tuned on the same sim logs | 0.874 | 0.4 | -1.98 | 16.1 | 0.34 | 38.3 | 22.1 | 11.2 | 11.2 | 2.02 |
| learned, command history only | 0.713 | 0.1 | -1.74 | 0.0 | 0.00 | 0.2 | 0.2 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.759 | 0.2 | -1.67 | 14.0 | 0.53 | 25.0 | 11.0 | 2.9 | 1.9 | 1.32 |
| learned, probs + command (deployed) | 0.818 | 0.3 | -1.87 | 17.6 | 0.45 | 37.4 | 19.9 | 5.4 | 3.9 | 1.42 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.084 | [-0.147, -0.024] | ✓ |
| learned - reduced | correct direction % | -4.628 | [-14.033, +4.591] |  |
| learned - reduced | direction precision | -0.104 | [-0.298, +0.056] |  |
| learned - reduced | moving during cue % | -12.345 | [-28.081, +2.782] |  |
| learned - reduced | wrong direction % | -7.717 | [-19.157, +2.315] |  |
| learned - reduced | latency s | -0.607 | [-2.520, +0.360] |  |
| learned - reduced | false starts / trial | -0.067 | [-0.367, +0.233] |  |
| learned - reduced | RMS jerk | -1.119 | [-8.297, +6.088] |  |
| learned - raw | tracking NRMSE | -0.205 | [-0.298, -0.113] | ✓ |
| learned - raw | correct direction % | -14.572 | [-26.580, -2.423] | ✗ |
| learned - raw | direction precision | +0.080 | [-0.199, +0.378] |  |
| learned - raw | moving during cue % | -36.938 | [-52.469, -20.621] | ✗ |
| learned - raw | wrong direction % | -22.365 | [-33.075, -12.136] | ✓ |
| learned - raw | latency s | -0.420 | [-0.860, +0.000] |  |
| learned - raw | false starts / trial | -0.200 | [-0.500, +0.100] |  |
| learned - raw | RMS jerk | -107.341 | [-127.786, -87.536] | ✓ |
| reduced - raw | tracking NRMSE | -0.121 | [-0.209, -0.029] | ✓ |
| reduced - raw | correct direction % | -9.944 | [-18.374, -1.934] | ✗ |
| reduced - raw | direction precision | +0.053 | [-0.178, +0.294] |  |
| reduced - raw | moving during cue % | -24.593 | [-33.568, -16.307] | ✗ |
| reduced - raw | wrong direction % | -14.649 | [-24.822, -4.230] | ✓ |
| reduced - raw | latency s | +0.586 | [-0.623, +1.923] |  |
| reduced - raw | false starts / trial | -0.133 | [-0.500, +0.233] |  |
| reduced - raw | RMS jerk | -106.222 | [-124.792, -87.608] | ✓ |

One subject (S058), two held-out runs, simulation only.
