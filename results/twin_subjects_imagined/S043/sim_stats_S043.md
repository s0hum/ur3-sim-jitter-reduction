# Fair comparison and trial-level statistics - S043 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 122.7 | -2.55 | 42.1 | 0.57 | 72.7 | 30.7 | 10.2 | 23.5 | 1.18 |
| Butterworth, Phase 5 params | 0.801 | 1.6 | -2.17 | 39.3 | 0.58 | 67.1 | 27.8 | 9.8 | 17.2 | 1.56 |
| Butterworth, re-tuned on the same sim logs | 0.790 | 1.0 | -2.08 | 37.9 | 0.58 | 64.6 | 26.7 | 8.8 | 16.7 | 1.71 |
| learned, command history only | 0.794 | 0.3 | -2.07 | 22.9 | 0.50 | 40.5 | 17.6 | 6.8 | 8.0 | 2.12 |
| learned, decoder probs only | 0.806 | 0.3 | -2.06 | 29.7 | 0.57 | 48.0 | 18.3 | 5.9 | 8.2 | 2.07 |
| learned, probs + command (deployed) | 0.797 | 0.3 | -2.03 | 33.0 | 0.56 | 55.0 | 22.0 | 6.8 | 8.5 | 1.96 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.025 | [-0.077, +0.029] |  |
| learned - reduced | correct direction % | -5.229 | [-12.182, +2.056] |  |
| learned - reduced | direction precision | +0.050 | [-0.053, +0.159] |  |
| learned - reduced | moving during cue % | -13.262 | [-22.370, -3.910] | ✗ |
| learned - reduced | wrong direction % | -8.033 | [-15.263, -1.001] | ✓ |
| learned - reduced | latency s | +0.359 | [-0.082, +0.797] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.533, +0.033] |  |
| learned - reduced | RMS jerk | -4.902 | [-12.692, +2.693] |  |
| learned - raw | tracking NRMSE | -0.066 | [-0.128, -0.003] | ✓ |
| learned - raw | correct direction % | -10.071 | [-17.416, -2.583] | ✗ |
| learned - raw | direction precision | +0.062 | [-0.043, +0.164] |  |
| learned - raw | moving during cue % | -24.590 | [-33.700, -15.352] | ✗ |
| learned - raw | wrong direction % | -14.519 | [-21.403, -7.671] | ✓ |
| learned - raw | latency s | +0.637 | [+0.219, +1.053] | ✗ |
| learned - raw | false starts / trial | -0.333 | [-0.700, +0.000] |  |
| learned - raw | RMS jerk | -95.103 | [-109.374, -80.178] | ✓ |
| reduced - raw | tracking NRMSE | -0.041 | [-0.065, -0.017] | ✓ |
| reduced - raw | correct direction % | -4.842 | [-6.964, -2.696] | ✗ |
| reduced - raw | direction precision | +0.011 | [-0.022, +0.042] |  |
| reduced - raw | moving during cue % | -11.328 | [-15.712, -6.349] | ✗ |
| reduced - raw | wrong direction % | -6.486 | [-10.557, -2.073] | ✓ |
| reduced - raw | latency s | +0.368 | [+0.203, +0.529] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.400, +0.200] |  |
| reduced - raw | RMS jerk | -90.201 | [-106.136, -74.053] | ✓ |

One subject (S043), two held-out runs, simulation only.
