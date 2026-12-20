# 5-class vs per-task 3-class decoders: run-drift confound (imagined task)

106 subjects. Held-out test runs, window level. The 5-class decoders are the ones used everywhere else (not retrained); the 3-class decoders are trained here on the same task's training runs + R01 with the same preprocessing, windows, CSP+LDA and rest balancing. Chance for a 3-class balanced accuracy is 0.33.

| test run | 5-class, scored within task | 3-class | difference (3 - 5) | Wilcoxon p | subjects 3-class better | cue windows called as the other task % | rest false calls naming own task (chance 0.5) | p vs 0.5 |
|---|---|---|---|---|---|---|---|---|
| left/right (R11/R12) | 0.230 | 0.476 | +0.247 | 1.94e-18 | 99/106 | 61.6 | 0.30 (n=105) | 7.76e-09 |
| fists/feet (R13/R14) | 0.406 | 0.492 | +0.086 | 8.39e-12 | 87/106 | 23.0 | 0.73 (n=105) | 4.87e-11 |

How to read it: if "rest false calls naming own task" is well above 0.5, the 5-class decoder can tell which run it is in during rest, i.e. it uses run-to-run drift. If "cue windows called as the other task" is low and the 3-class decoder is not better, the 5-class setup is not costing accuracy. Rest-same-task needs at least 5 false rest calls per subject and run; other subjects are left out.
