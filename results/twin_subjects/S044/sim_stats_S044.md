# Fair comparison and trial-level statistics - S044 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.887 | 111.7 | -3.08 | 23.3 | 0.48 | 50.8 | 27.4 | 10.7 | 16.5 | 0.88 |
| Butterworth, Phase 5 params | 0.851 | 1.4 | -2.26 | 22.1 | 0.51 | 46.0 | 23.9 | 12.7 | 12.4 | 0.93 |
| Butterworth, re-tuned on the same sim logs | 0.839 | 0.9 | -2.12 | 21.4 | 0.51 | 44.1 | 22.7 | 11.7 | 11.4 | 1.04 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.722 | 2.7 | -1.85 | 1.4 | 0.50 | 2.8 | 1.5 | 4.4 | 0.7 | 1.82 |
| learned, probs + command (deployed) | 0.717 | 3.3 | -2.05 | 3.1 | 0.50 | 4.9 | 1.7 | 4.9 | 2.9 | 2.83 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.107 | [-0.183, -0.037] | ✓ |
| learned - reduced | correct direction % | -18.211 | [-29.092, -8.475] | ✗ |
| learned - reduced | direction precision | -0.323 | [-0.807, +0.161] |  |
| learned - reduced | moving during cue % | -39.164 | [-51.629, -26.746] | ✗ |
| learned - reduced | wrong direction % | -20.953 | [-32.956, -10.090] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.600 | [-0.833, -0.400] | ✓ |
| learned - reduced | RMS jerk | -15.003 | [-22.101, -8.129] | ✓ |
| learned - raw | tracking NRMSE | -0.144 | [-0.222, -0.074] | ✓ |
| learned - raw | correct direction % | -21.779 | [-32.607, -11.744] | ✗ |
| learned - raw | direction precision | -0.199 | [-0.643, +0.297] |  |
| learned - raw | moving during cue % | -47.783 | [-60.961, -34.426] | ✗ |
| learned - raw | wrong direction % | -26.003 | [-39.821, -13.524] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.567 | [-0.800, -0.333] | ✓ |
| learned - raw | RMS jerk | -90.033 | [-105.472, -73.313] | ✓ |
| reduced - raw | tracking NRMSE | -0.037 | [-0.065, -0.013] | ✓ |
| reduced - raw | correct direction % | -3.568 | [-6.395, -0.524] | ✗ |
| reduced - raw | direction precision | -0.008 | [-0.054, +0.039] |  |
| reduced - raw | moving during cue % | -8.619 | [-13.226, -3.748] | ✗ |
| reduced - raw | wrong direction % | -5.050 | [-9.565, -0.454] | ✓ |
| reduced - raw | latency s | +0.465 | [+0.175, +0.680] | ✗ |
| reduced - raw | false starts / trial | +0.033 | [-0.233, +0.267] |  |
| reduced - raw | RMS jerk | -75.029 | [-89.818, -59.143] | ✓ |

One subject (S044), two held-out runs, simulation only.
