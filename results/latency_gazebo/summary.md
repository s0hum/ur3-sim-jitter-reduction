# Per-stage latency (Gazebo, pipeline v3)

Median seconds over cue trials where every stage reached the cued direction within the cue (+1 s). Decoder = cue onset to first correct decision (includes the 2 s EEG window); mapper + decision filter = decision to mapper command; command stage = mapper command to controller command at >= 50 % of the cued velocity (0 for raw); arm = controller command to measured joint velocity at >= 50 %. Times are logger arrival times. Sessions: 20261220-100850_test_raw_R11_s0, 20261220-101112_test_raw_R13_s0, 20261220-101332_test_reduced_R11_s0, 20261220-101551_test_reduced_R13_s0, 20261220-101811_test_learned_R11_s0, 20261220-102030_test_learned_R13_s0, 20261220-105627_test_raw_R11_s0, 20261220-105850_test_raw_R13_s0, 20261220-110113_test_reduced_R11_s0, 20261220-110332_test_reduced_R13_s0, 20261220-110554_test_learned_R11_s0, 20261220-110813_test_learned_R13_s0.

| subject | condition | trials used / cue trials | decoder | mapper_and_decision_filter | command_stage | arm | total |
|---|---|---|---|---|---|---|---|
| S001 | raw | 19 / 30 | 2.25 | 0.02 | -0.00 | 0.00 | 2.27 |
| S001 | reduced | 17 / 30 | 2.25 | 0.26 | 0.32 | 0.00 | 2.84 |
| S001 | learned | 12 / 30 | 2.00 | 0.01 | -0.18 | 0.00 | 1.72 |
| S002 | raw | 20 / 30 | 2.13 | 0.01 | -0.00 | 0.00 | 2.14 |
| S002 | reduced | 16 / 30 | 2.00 | 0.01 | 0.32 | 0.00 | 2.46 |
| S002 | learned | 14 / 30 | 1.38 | 0.01 | 0.65 | 0.00 | 1.83 |

Trials where any stage never reached the cued direction are left out, so the sets of trials differ between conditions; compare conditions with that in mind. Gazebo velocity-mode arm (fitted lag about 0).
