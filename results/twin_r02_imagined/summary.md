# False activations during sustained rest: R02 (imagined decoders, offline twin)

106 subjects. R02 is the eyes-closed baseline (about 1.0 min, all rest), never used in training. Every movement is a false activation. Each subject's own imagined-task decoder, Phase 5 reducer and twin-trained learned mitigator. Offline twin with the Gazebo-fitted arm. No synthetic jitter.

**Decoder level (raw argmax, mean over subjects):** 27.6 % of decisions were not rest; 6.4 non-rest decision onsets per minute.

**Caveat:** R02 is eyes closed (strong alpha). The decoder's rest training data (R01 and task-run T0) is eyes open, so R02 may produce more false activations than eyes-open rest would.

## Arm level, mean across subjects

| condition | false starts/min | moving during rest % | reversals/min |
|---|---|---|---|
| raw decoder output | 6.0 | 15.6 | 5.4 |
| decision filter only | 2.9 | 12.3 | 2.0 |
| Butterworth command stage only | 5.7 | 13.9 | 3.4 |
| both stages (Phase 5) | 3.3 | 11.7 | 1.8 |
| learned mitigator | 3.5 | 9.1 | 2.1 |

## Paired differences vs raw

Mean per-subject difference, 95 % bootstrap CI, Wilcoxon signed-rank p, subjects better.

### decision - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -3.11 | [-3.91, -2.39] | 0.000 | 71/106 |
| moving during rest % | -3.33 | [-4.17, -2.56] | 0.000 | 67/106 |
| reversals/min | -3.38 | [-4.46, -2.41] | 0.000 | 55/106 |

### command - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -0.32 | [-0.89, +0.30] | 0.050 | 43/106 |
| moving during rest % | -1.73 | [-2.33, -1.24] | 0.000 | 74/106 |
| reversals/min | -2.03 | [-2.74, -1.41] | 0.000 | 48/106 |

### reduced - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -2.78 | [-3.61, -1.98] | 0.000 | 68/106 |
| moving during rest % | -3.91 | [-4.84, -3.06] | 0.000 | 76/106 |
| reversals/min | -3.60 | [-4.69, -2.61] | 0.000 | 58/106 |

### learned - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -2.51 | [-3.55, -1.49] | 0.000 | 60/106 |
| moving during rest % | -6.50 | [-9.16, -4.01] | 0.000 | 67/106 |
| reversals/min | -3.33 | [-4.64, -2.14] | 0.000 | 50/106 |

Simulation only (offline twin), healthy subjects, offline replay.
