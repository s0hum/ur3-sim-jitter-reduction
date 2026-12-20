# False activations during sustained rest: R02 (executed decoders, offline twin)

106 subjects. R02 is the eyes-closed baseline (about 1.0 min, all rest), never used in training. Every movement is a false activation. Each subject's own executed-task decoder, Phase 5 reducer and twin-trained learned mitigator. Offline twin with the Gazebo-fitted arm. No synthetic jitter.

**Decoder level (raw argmax, mean over subjects):** 20.1 % of decisions were not rest; 5.8 non-rest decision onsets per minute.

**Caveat:** R02 is eyes closed (strong alpha). The decoder's rest training data (R01 and task-run T0) is eyes open, so R02 may produce more false activations than eyes-open rest would.

## Arm level, mean across subjects

| condition | false starts/min | moving during rest % | reversals/min |
|---|---|---|---|
| raw decoder output | 5.3 | 12.5 | 4.7 |
| decision filter only | 4.1 | 11.1 | 3.0 |
| Butterworth command stage only | 5.2 | 11.2 | 3.1 |
| both stages (Phase 5) | 4.1 | 10.3 | 2.4 |
| learned mitigator | 3.8 | 9.6 | 2.2 |

## Paired differences vs raw

Mean per-subject difference, 95 % bootstrap CI, Wilcoxon signed-rank p, subjects better.

### decision - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -1.19 | [-1.58, -0.83] | 0.000 | 46/106 |
| moving during rest % | -1.43 | [-1.88, -1.02] | 0.000 | 60/106 |
| reversals/min | -1.65 | [-2.22, -1.15] | 0.000 | 42/106 |

### command - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -0.03 | [-0.48, +0.46] | 0.431 | 36/106 |
| moving during rest % | -1.34 | [-1.69, -1.01] | 0.000 | 73/106 |
| reversals/min | -1.56 | [-2.07, -1.11] | 0.000 | 47/106 |

### reduced - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -1.11 | [-1.62, -0.59] | 0.000 | 54/106 |
| moving during rest % | -2.27 | [-2.83, -1.75] | 0.000 | 77/106 |
| reversals/min | -2.32 | [-3.02, -1.70] | 0.000 | 53/106 |

### learned - raw

| metric | mean diff | 95 % CI | p | better |
|---|---|---|---|---|
| false starts/min | -1.49 | [-2.32, -0.64] | 0.000 | 60/106 |
| moving during rest % | -2.95 | [-5.12, -0.90] | 0.001 | 61/106 |
| reversals/min | -2.51 | [-3.64, -1.45] | 0.000 | 53/106 |

Simulation only (offline twin), healthy subjects, offline replay.
