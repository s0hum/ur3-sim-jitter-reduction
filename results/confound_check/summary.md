# 5-class vs per-task 3-class decoders: run-drift confound (executed task)

106 subjects. Held-out test runs, window level. The 5-class decoders are the ones used everywhere else (not retrained); the 3-class decoders are trained here on the same task's training runs + R01 with the same preprocessing, windows, CSP+LDA and rest balancing. Chance for a 3-class balanced accuracy is 0.33.

| test run | 5-class, scored within task | 3-class | difference (3 - 5) | Wilcoxon p | subjects 3-class better | cue windows called as the other task % | rest false calls naming own task (chance 0.5) | p vs 0.5 |
|---|---|---|---|---|---|---|---|---|
| left/right (R11/R12) | 0.381 | 0.613 | +0.232 | 3.48e-18 | 96/106 | 52.3 | 0.35 (n=99) | 3.16e-05 |
| fists/feet (R13/R14) | 0.557 | 0.663 | +0.106 | 4.72e-12 | 89/106 | 25.0 | 0.71 (n=97) | 4.11e-08 |

How to read it: if "rest false calls naming own task" is well above 0.5, the 5-class decoder can tell which run it is in during rest, i.e. it uses run-to-run drift. If "cue windows called as the other task" is low and the 3-class decoder is not better, the 5-class setup is not costing accuracy. Rest-same-task needs at least 5 false rest calls per subject and run; other subjects are left out.
