# Fair comparison and trial-level statistics - S082 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 158.7 | -2.55 | 17.9 | 0.26 | 69.7 | 51.8 | 13.2 | 34.4 | 2.18 |
| Butterworth, Phase 5 params | 0.969 | 2.1 | -2.29 | 15.5 | 0.25 | 62.1 | 46.6 | 17.1 | 23.0 | 2.21 |
| Butterworth, re-tuned on the same sim logs | 0.975 | 1.0 | -2.21 | 14.4 | 0.23 | 62.9 | 48.6 | 10.2 | 19.9 | 2.40 |
| learned, command history only | 1.051 | 10.9 | -3.02 | 10.3 | 0.17 | 67.3 | 56.9 | 29.3 | 34.2 | 2.41 |
| learned, decoder probs only | 0.802 | 4.3 | -1.91 | 1.3 | 0.04 | 23.7 | 22.4 | 5.4 | 3.6 | 3.06 |
| learned, probs + command (deployed) | 0.881 | 5.8 | -2.82 | 1.9 | 0.05 | 35.2 | 33.3 | 12.7 | 6.3 | 2.50 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.181 | [-0.250, -0.113] | ✓ |
| learned - reduced | correct direction % | -12.035 | [-20.680, -4.783] | ✗ |
| learned - reduced | direction precision | -0.066 | [-0.243, +0.113] |  |
| learned - reduced | moving during cue % | -41.848 | [-54.603, -28.864] | ✗ |
| learned - reduced | wrong direction % | -29.813 | [-42.242, -17.678] | ✓ |
| learned - reduced | latency s | +2.047 | [+0.360, +3.180] | ✗ |
| learned - reduced | false starts / trial | -0.300 | [-0.667, +0.067] |  |
| learned - reduced | RMS jerk | -11.388 | [-20.392, -1.947] | ✓ |
| learned - raw | tracking NRMSE | -0.236 | [-0.314, -0.161] | ✓ |
| learned - raw | correct direction % | -16.401 | [-24.037, -9.312] | ✗ |
| learned - raw | direction precision | -0.123 | [-0.322, +0.082] |  |
| learned - raw | moving during cue % | -53.707 | [-65.427, -41.771] | ✗ |
| learned - raw | wrong direction % | -37.305 | [-50.097, -24.980] | ✓ |
| learned - raw | latency s | +1.587 | [+0.360, +3.760] | ✗ |
| learned - raw | false starts / trial | -0.400 | [-0.833, +0.033] |  |
| learned - raw | RMS jerk | -125.781 | [-146.546, -104.452] | ✓ |
| reduced - raw | tracking NRMSE | -0.055 | [-0.102, -0.008] | ✓ |
| reduced - raw | correct direction % | -4.366 | [-11.209, +2.427] |  |
| reduced - raw | direction precision | -0.030 | [-0.159, +0.087] |  |
| reduced - raw | moving during cue % | -11.859 | [-19.436, -3.733] | ✗ |
| reduced - raw | wrong direction % | -7.492 | [-15.454, +1.002] |  |
| reduced - raw | latency s | +1.076 | [+0.704, +1.389] | ✗ |
| reduced - raw | false starts / trial | -0.100 | [-0.567, +0.333] |  |
| reduced - raw | RMS jerk | -114.393 | [-138.082, -90.707] | ✓ |

One subject (S082), two held-out runs, simulation only.
