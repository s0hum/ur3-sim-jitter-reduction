# Progress summary

Sohum Gupta, mentored by Dr. Anirban Chakraborty (Michigan State University). Last updated 2026-12-20.

This file is a short record of everything done on the project so far. The research plan is in [`RESEARCH_PLAN_v3.md`](RESEARCH_PLAN_v3.md). The full record of which data came from which run and which code is in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). The to-do list is in [`NEXT_STEPS.md`](NEXT_STEPS.md).

## 1. What the project is

My project measures how the errors of a motor BCI decoder turn into errors in arm motion. Real EEG from PhysioNet EEGMMIDB is decoded by a 5-class CSP + LDA decoder (left fist, right fist, both fists, both feet, rest) at 4 decisions per second. The decisions drive a simulated UR3 arm in ROS 2 Lyrical and Gazebo Harmonic. Left and right move the base pan joint, and fists and feet move the shoulder lift joint. I then test three ways of reducing the jitter: a decision filter, a Butterworth command stage, and a learned second-stage decoder. I score each one on the arm's measured motion, not only on classifier accuracy.

The project asks three questions:
- **RQ1:** How does real decoder error carry over into arm motion? Is there a knee?
- **RQ2:** What does each mitigation stage add, and what does it cost in latency?
- **RQ3:** Do motion metrics catch differences that decoder accuracy misses?

## 2. Timeline

| when | what happened |
|---|---|
| Fall 2026 | Built the UR3 sim with velocity control, the command mapper and soft joint limits. Built the EEG replay node, the 5-class decoder and the decision filter. |
| Sep 2026 | Research Plan v2. It used injected synthetic jitter (Gaussian noise, tremor, spurious and dropped commands) and a synthetic decoder. |
| Oct to Dec 2026 | Built the two-stage Butterworth reducer and Phase 6: session logging (`sim_logger`), the learned mitigator, `evaluate_sim`, `compare_stages`, and the offline twin simulator (`sim_twin`). |
| 2026-12-18 | First Gazebo runs. Found and fixed two bugs: the soft limits were only enforced by the mapper, and a joint parked on a limit flickered across it (fixed with hysteresis). |
| 2026-12-18 | **Pipeline v3.** Removed all synthetic jitter. Every number now comes from the real decoder's output on real EEG. All earlier numbers are marked as superseded. |
| 2026-12-19 | Ran all 106 subjects through the twin, executed task and imagined task (raw, Butterworth, learned). |
| 2026-12-20 morning | Gazebo checks of the twin on S001 and S002 (executed task). Found that the old S001 Gazebo run used older code, so I moved it out and re-ran S001. Fixed git tagging so that run logs don't mark sessions `+dirty`. |
| 2026-12-20 midday | RQ2 ablation (decision filter only, command stage only), R02 sustained-rest test, RQ3 decision-filter sweep, 5-class vs 3-class confound check, per-stage latency, PSD figure. Data collection finished. |
| 2026-12-20 afternoon | RQ1 analysis (across and within subjects), RQ2 tables and figure, Gazebo check of the twin on the imagined task (S002). |

## 3. Data collected

All data is PhysioNet EEGMMIDB v1.0.0. There are 106 usable subjects (S088, S092 and S100 are excluded). The executed task trains on runs 1, 3, 5, 7, 9 and tests on 11, 13. The imagined task trains on runs 1, 4, 6, 8, 10 and tests on 12, 14. Test runs are never used to tune anything. The mitigation stages are trained on out-of-fold decoder output, so they only ever see errors from a decoder that never saw that data.

| data set | size | where |
|---|---|---|
| Twin, executed and imagined (raw, Butterworth, learned) | 106 subjects x 11 sessions per task | `runs_twin/`, `runs_twin_imagined/`, `results/twin_subjects*/` |
| Gazebo, executed task | S001 (re-run on v3 code) and S002 | `runs/sim/`, `results/sim_*_S00*.md` |
| Gazebo, imagined task | S002 | `runs_gazebo_imagined/`, `results/gazebo_imagined/` |
| RQ2 ablation (decision only, command only) | 106 x 2 tasks | `runs_twin_rq2*/`, `results/twin_rq2*/` |
| R02 sustained rest | 106 x 2 tasks x 5 conditions | `runs_twin_r02*/`, `results/twin_r02*/` |
| RQ3 sweep | 27 decision-filter settings x 106 x 2 tasks | `results/twin_rq3*/` |
| 5-class vs 3-class check | 106 x 2 tasks | `results/confound_check*/` |
| Per-stage latency | Gazebo S001 and S002 | `results/latency_gazebo/` |
| Raw EEG spectra | S001 to S010 | `results/psd/` |

## 4. Checks that the data is right

- **Twin vs Gazebo.** The twin matched Gazebo on the primary metrics (correct direction, direction precision, false starts, latency) for S001 and S002 on the executed task and S002 on the imagined task. Each simulator trained its own mitigator and picked the same output setting. This is significant because it means the 106-subject results from the twin can be trusted for the primary metrics. Two gaps remain: jerk reads about 25 % lower in the twin, and learned-mitigator latency differs by up to 0.58 s (measured on only 5 to 10 trials).
- **Reproducibility.** The RQ2, R02 and RQ3 runs recomputed the conditions that already existed, and they matched the earlier reports exactly (max deviation 0).
- **Provenance.** Every session records its git commit. I checked them all, and the only `+dirty` tags came from log files, untracked result folders or figure files, never from code changes. See `DATA_PROVENANCE.md`.

## 5. Results

### RQ1: decoder error vs arm motion

Across 212 operating points (106 subjects x 2 tasks), better decoders (higher Cohen's kappa) give more correct-direction movement (Spearman ρ +0.66) and higher direction precision (ρ +0.79). Latency and smoothness (SPARC, LDLJ) barely change with decoder quality (ρ about 0). No knee is supported: the hinge model never beats a straight line by the ΔAIC ≤ −2 rule on the pooled data. This shows that H1 is not supported as written. The relationship is closer to linear for direction, and flat for smoothness and latency.

Within each subject, across the 27 RQ3 filter settings, higher filtered kappa goes with more correct direction (median ρ +0.83 executed, +0.65 imagined) and lower latency. It also goes with more false starts (+0.67, +0.62) and lower SPARC. This shows a real trade-off: a filter setting that makes the decisions more accurate can still make the arm less smooth.

Figures: `docs/figures/fig_rq1.png`, `docs/figures/fig_rq1_within.png`.

### RQ2: what each stage adds and costs

Change vs raw decoder output, mean of 106 subjects (executed / imagined):

| stage | correct direction (points) | false starts/min | SPARC | latency s |
|---|---|---|---|---|
| decision filter only | −1.8 / −3.2 | −1.0 / −4.0 | +0.09 / +0.27 | +0.08 / +0.01 |
| command stage only | −2.7 / −2.5 | +3.4 / +3.9 | +0.45 / +0.36 | +0.22 / +0.05 |
| both stages | −4.0 / −4.7 | +1.1 / −1.7 | +0.53 / +0.60 | +0.29 / +0.15 |
| learned mitigator | −4.8 / −8.3 | −1.1 / −1.3 | +0.59 / +0.48 | +0.00 / +0.15 |

On R02 (one minute of sustained rest), the decision filter cut false starts by 1.2 / 3.1 per minute. This shows that H2 is partly supported. The decision filter does reduce false starts, and the command stage does improve smoothness at a latency cost (smaller than the 0.5 to 0.7 s the plan expected). The learned model keeps the smoothness gain without the latency, but every stage lowers correct-direction time. Imagined-task latency changes are not significant after Holm correction. Confidence intervals and paired statistics are in `results/rq2_paper/` and `results/twin_rq2*/summary.md`. Figure: `docs/figures/fig_rq2.png`.

### RQ3: motion metrics vs accuracy

There are 16 (executed) and 6 (imagined) pairs of decision-filter settings with indistinguishable decision accuracy but clearly different false starts or SPARC (Bonferroni over 351 pairs). This supports H3, because accuracy alone does not predict how smoothly the arm moves.

### Latency

From cue to first correct decision takes about 2 s, mostly because of the 2 s EEG window. The Butterworth command stage adds about 0.3 s. The mapper and the arm add almost nothing.

## 6. Limitations

- **5-class decoder.** Per-task 3-class decoders beat the 5-class decoders within task in every group (left/right balanced accuracy 0.38 vs 0.61 executed, 0.23 vs 0.48 imagined). The 5-class decoder calls 52 % / 62 % of left/right cues fists or feet. All data uses the 5-class decoders. Figure: `docs/figures/fig_5class_vs_3class.png`.
- **Twin vs Gazebo.** Jerk and SPARC don't transfer well, so they stay secondary metrics. Learned latency differs by up to 0.58 s.
- **R02 is eyes closed**, but the decoders' rest training data is eyes open.
- **Imagined reducer fallbacks.** About 39 subjects' imagined reducers fell back to the widest setting.
- **Scope.** Healthy subjects, offline replay, simulated arm. No claims about patients.
- **The learned mitigator is trained on the cue**, so it partly re-decodes. I report it as a decision-stage method.

## 7. What's left

1. **Decide with Dr. Chakraborty** whether to keep the 5-class decoders and report the confound as a limitation, or switch to per-task decoders (about 10+ hours of re-runs).
2. Write the technical report, then the poster and paper.
3. Optional: per-task 3-class decoders as extra RQ1 operating points; window-length sweep.
