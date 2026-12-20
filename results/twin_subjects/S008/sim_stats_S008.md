# Fair comparison and trial-level statistics - S008 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 103.6 | -2.57 | 24.6 | 0.55 | 39.4 | 14.8 | 4.4 | 13.1 | 2.00 |
| Butterworth, Phase 5 params | 0.747 | 1.3 | -1.99 | 20.6 | 0.53 | 31.8 | 11.2 | 4.4 | 9.2 | 2.57 |
| Butterworth, re-tuned on the same sim logs | 0.753 | 2.3 | -2.05 | 21.9 | 0.54 | 34.1 | 12.2 | 6.3 | 11.9 | 2.24 |
| learned, command history only | 0.709 | 0.4 | -1.85 | 12.6 | 0.48 | 13.4 | 0.8 | 2.0 | 2.4 | 2.64 |
| learned, decoder probs only | 0.791 | 0.6 | -1.96 | 20.0 | 0.43 | 39.4 | 19.4 | 3.4 | 4.8 | 1.10 |
| learned, probs + command (deployed) | 0.740 | 0.5 | -1.78 | 16.0 | 0.44 | 24.9 | 8.9 | 2.9 | 3.4 | 3.29 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.036 | [-0.087, +0.013] |  |
| learned - reduced | correct direction % | -4.529 | [-8.149, -1.269] | ✗ |
| learned - reduced | direction precision | -0.053 | [-0.249, +0.145] |  |
| learned - reduced | moving during cue % | -11.490 | [-18.280, -5.358] | ✗ |
| learned - reduced | wrong direction % | -6.961 | [-13.091, -1.317] | ✓ |
| learned - reduced | latency s | +0.144 | [+0.022, +0.272] | ✗ |
| learned - reduced | false starts / trial | -0.167 | [-0.400, +0.033] |  |
| learned - reduced | RMS jerk | +1.206 | [-3.945, +6.153] |  |
| learned - raw | tracking NRMSE | -0.058 | [-0.114, -0.005] | ✓ |
| learned - raw | correct direction % | -8.623 | [-13.141, -4.568] | ✗ |
| learned - raw | direction precision | -0.069 | [-0.246, +0.087] |  |
| learned - raw | moving during cue % | -19.358 | [-27.544, -11.674] | ✗ |
| learned - raw | wrong direction % | -10.735 | [-17.801, -4.200] | ✓ |
| learned - raw | latency s | +0.622 | [+0.395, +0.909] | ✗ |
| learned - raw | false starts / trial | -0.100 | [-0.300, +0.067] |  |
| learned - raw | RMS jerk | -75.645 | [-94.395, -56.418] | ✓ |
| reduced - raw | tracking NRMSE | -0.022 | [-0.037, -0.008] | ✓ |
| reduced - raw | correct direction % | -4.094 | [-6.536, -1.728] | ✗ |
| reduced - raw | direction precision | -0.002 | [-0.070, +0.059] |  |
| reduced - raw | moving during cue % | -7.868 | [-10.972, -4.905] | ✗ |
| reduced - raw | wrong direction % | -3.774 | [-5.581, -2.073] | ✓ |
| reduced - raw | latency s | +0.519 | [+0.340, +0.772] | ✗ |
| reduced - raw | false starts / trial | +0.067 | [-0.167, +0.333] |  |
| reduced - raw | RMS jerk | -76.851 | [-94.196, -58.837] | ✓ |

One subject (S008), two held-out runs, simulation only.
