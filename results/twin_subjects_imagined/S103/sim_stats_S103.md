# Fair comparison and trial-level statistics - S103 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.855 | 70.5 | -2.48 | 0.8 | 0.05 | 28.8 | 28.0 | 2.3 | 9.1 | 1.50 |
| Butterworth, Phase 5 params | 0.807 | 0.2 | -1.93 | 0.8 | 0.02 | 20.6 | 19.8 | 5.1 | 5.2 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 0.833 | 0.9 | -1.92 | 0.6 | 0.01 | 25.9 | 25.3 | 7.0 | 6.9 | 1.35 |
| learned, command history only | 0.723 | 0.1 | -2.33 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.918 | 0.1 | -2.32 | 23.9 | 0.27 | 72.1 | 48.2 | 5.1 | 1.2 | 0.00 |
| learned, probs + command (deployed) | 0.896 | 0.2 | -2.22 | 21.9 | 0.30 | 64.0 | 42.1 | 6.1 | 1.0 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.060 | [-0.107, -0.021] | ✓ |
| learned - reduced | correct direction % | +3.333 | [+0.000, +10.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -5.836 | [-19.016, +7.260] |  |
| learned - reduced | wrong direction % | -9.169 | [-20.650, +1.826] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.000 | [-0.233, +0.200] |  |
| learned - reduced | RMS jerk | -3.478 | [-9.001, +1.531] |  |
| learned - raw | tracking NRMSE | -0.127 | [-0.186, -0.072] | ✓ |
| learned - raw | correct direction % | +2.511 | [-1.900, +9.811] |  |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | -21.279 | [-36.341, -6.576] | ✗ |
| learned - raw | wrong direction % | -23.790 | [-37.033, -11.762] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.033 | [-0.133, +0.200] |  |
| learned - raw | RMS jerk | -45.769 | [-67.161, -25.694] | ✓ |
| reduced - raw | tracking NRMSE | -0.066 | [-0.108, -0.026] | ✓ |
| reduced - raw | correct direction % | -0.822 | [-2.277, +0.000] |  |
| reduced - raw | direction precision | -0.009 | [-0.028, +0.000] |  |
| reduced - raw | moving during cue % | -15.443 | [-26.294, -5.393] | ✗ |
| reduced - raw | wrong direction % | -14.621 | [-25.083, -5.007] | ✓ |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | +0.033 | [-0.133, +0.200] |  |
| reduced - raw | RMS jerk | -42.291 | [-62.720, -23.274] | ✓ |

One subject (S103), two held-out runs, simulation only.
