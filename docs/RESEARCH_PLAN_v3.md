# Research Plan v3: Real-Decoder Jitter in an EEG-Driven Simulated UR3

Sohum Gupta, mentored by Dr. Anirban Chakraborty (Michigan State University). Revised 2026-12-18. Replaces Research Plan v2 (September 2026).

**The one rule from now on:** every number comes from PhysioNet EEGMMIDB v1.0.0. No synthetic jitter is injected into training or evaluation. "Jitter" means what the real decoder does to the arm when it reads real EEG.

---

## 1. Why v2 had to change

v2 built the project around a jitter-injection testbed: Gaussian velocity noise, a 4–6 Hz "Parkinsonian tremor", spurious commands and dropped commands, all added after the decoder. It also built the headline experiment around a synthetic decoder with a chosen accuracy *p* and false-activation rate *f*. Both have the same flaw.

1. **The noise model wasn't grounded in the data.** A CSP+LDA BCI outputs a class four times a second. Its errors are discrete: the wrong class, flicker between classes, false activations during rest, late onsets. Gaussian noise on joint velocity and a 5 Hz sinusoid don't come out of any decoder. Tremor is a property of a patient's limb, not of an EEG classifier's output, and EEGMMIDB subjects are healthy.
2. **The evaluation was circular.** A low-pass filter tested against injected high-frequency noise mostly shows that the filter removes the noise it was designed to remove. The S001 Phase 5 table shows this: the Butterworth stage cut RMS jerk from 310 to 1.6, but tracking NRMSE barely moved (0.949 → 0.893). Most of that jerk was the injected noise, not anything the decoder did.
3. **The synthetic error-propagation sweep only reaches reality at one anchor point.** A reviewer will ask whether the synthetic curve's shape matches how a real decoder fails (errors cluster in time and around cue onsets; they aren't i.i.d.). We can't answer that from synthetic data.
4. **Scope that no longer applies.** Liu2024 (stroke) and BCI IV 2a/2b are out: EEGMMIDB only. The clinical framing goes with them, so every claim is about healthy subjects' EEG, replayed offline.
5. **Small things.** v2 said Ubuntu 22.04 + ROS 2 Humble. The repo actually runs ROS 2 Lyrical + Gazebo Harmonic. v2's title says *motor imagery*, but every result so far uses *executed* movement (runs 3/5/7/9 → 11/13). That has to be stated and decided (§5).

**What survives from v2, and is still the contribution:** measuring a BCI-driven arm by its *motion* (SPARC, LDLJ, false starts/min, latency, correct-direction time), not only by classifier accuracy. We drop "jitter-injection testbed" as a contribution and replace it with "the first measurement of how real decoder error turns into arm motion, on real EEG, closed-loop in a physics simulator".

**Note for the mentor conversation.** On 2026-10-02 Dr. Chakraborty suggested EEG data augmentation (added noise, time shifts, amplitude scaling) to grow the training set. That is synthetic data, so it's out under the new rule. Say this to him explicitly. The real-data way to get more training data is more EEGMMIDB subjects and runs (§4). If he strongly prefers augmentation, run it only as a separate, labelled ablation, never in the main pipeline.

## 2. Contribution (two lines, as the mentor asked)

> We measure, on real EEG from PhysioNet EEGMMIDB replayed through a closed-loop simulated UR3, how a motor BCI decoder's errors become arm-motion errors. We show which kind of mitigation reduces them (decision-stage smoothing, command-stage filtering, a learned second-stage decoder) and what each one costs in latency.

What we must **not** claim:

| Don't say | Why | Say instead |
|---|---|---|
| "Our filter removes jitter" | Low-pass filtering decoder output is decades old | "We quantify what each mitigation stage buys and costs on real decoder output, in kinematic terms" |
| "First BCI jitter testbed" | No longer the contribution, and it was synthetic | "Open, reproducible pipeline: real EEG → decoder → ROS 2 → simulated arm, fully logged" |
| "Works for patients / Parkinson's" | Healthy subjects only, offline replay | "Healthy-subject EEG, simulation only" |
| "Learned mitigator is a better filter" | The Phase 6 ablation shows its gain comes from reading the decoder probabilities | "A learned *decision-stage* model removes the latency penalty of filtering" |
| "First to use SPARC for BCI arms" | Not proven until a systematic search is done | Only after IEEE Xplore and Scopus full-text searches; otherwise "applied to…" |

## 3. Research questions

**RQ1 (headline). How does real decoder error propagate into arm motion?**
Every (subject × task × decoder variant) is one real operating point. Its x-axis values are decision accuracy, Cohen's κ and false activations/min during rest. Its y-axis values, measured on `/joint_states`, are correct-direction %, false starts/min, SPARC, LDLJ and latency.
*H1: motion quality degrades non-linearly with decoder error, and there's a knee below which better classification buys little smoother motion.*
This is the v2 sweep done with real data. The spread comes from about 106 subjects instead of a dial.

**RQ2 (ablation). What does each mitigation stage contribute, on identical real decoder output?**
Conditions: raw / decision filter only / command reducer only / both / learned (probs + command, probs only, command only).
*H2: decision-stage methods reduce false starts; command-stage low-pass reduces jerk but adds about 0.5–0.7 s of latency; the learned decision-stage model keeps most of the benefit without the latency.*

**RQ3 (metric validation). Do motion metrics see what accuracy misses?**
*H3: some pairs of configurations have statistically indistinguishable decision accuracy but clearly different SPARC or false starts/min.* Candidates are decision-filter settings that leave accuracy unchanged but change switching rate.

**Latency (mentor's question from the second call).** Measure decoder + pipeline delay once per configuration. Report it against physiological reference values and don't optimise it. The latency added by each mitigation stage is a headline result in RQ2.

## 4. Data: PhysioNet EEGMMIDB only

- 109 subjects, 64 channels, 160 Hz, 14 runs each. Exclude S088, S092 and S100 (bad annotations or sampling), leaving 106 usable subjects.
- Runs: R01 and R02 are baselines (eyes open, eyes closed). R03/R07/R11 are executed left/right fist; R04/R08/R12 imagined left/right. R05/R09/R13 are executed fists/feet; R06/R10/R14 imagined fists/feet. T0 is rest between cues.
- **Within-subject split (unchanged):** executed task trains on R01, R03, R05, R07, R09 and tests on R11, R13. Imagined task trains on R04, R06, R08, R10 and tests on R12, R14. Test runs are never used to tune anything.
- **Training data for the mitigation stages:** blocked out-of-fold decoder output on the training runs (4 blocks per run, guard gap), so the reducer and the learned model see realistic, never-seen-before decoder errors. Nothing is injected.
- **Rest / false activations:** T0 intervals in the test runs. Proposed improvement: also hold out R02 (eyes-closed baseline, 1 minute of sustained rest) as a test-only rest run, so false activations/min don't depend on 4-second T0 gaps. R02 is currently unused.
- **Unit of replication:** the subject. Cue trials within a subject are only for describing one subject's behaviour.

## 5. Decisions to make now

1. **Executed vs imagined.** Recommendation: report both. Use *imagined* as the primary BCI condition, because that's what a BCI user does. Use *executed* as the higher-accuracy condition: it extends the RQ1 x-axis and matches all results so far. Expect many imagined-movement subjects to sit near chance on 5 classes. That's a real point on the curve, not a failure.
2. **5-class vs per-task models.** Left/right and fists/feet come from different runs, so a 5-class decoder can partly learn run-to-run drift. Check this once: train per-task 3-class models (left/right/rest, fists/feet/rest) and compare. If the 5-class confusion is mostly across tasks, report it as a known confound.
3. **Primary metrics, fixed before looking at the multi-subject results:** correct-direction %, false starts/min during rest, and latency. Secondary: SPARC, LDLJ, NRMSE. NRMSE is secondary because it rewards an arm that barely moves.

## 6. Phases (the mentor's numbering)

| Phase | Content | Status |
|---|---|---|
| 1 | Data inventory, noise taxonomy (PSDs, 60 Hz line, EOG/EMG), rest windows | done 2026-12-20 (`results/psd/`, S001–S010) |
| 2 | Preprocessing (8–30 Hz, 60 Hz notch, 2 s windows, 0.25 s hop), CSP+LDA; Riemannian if time | done (5-class CSP+LDA, 106 subjects x 2 tasks); Riemannian cut; 5-class vs 3-class checked (§5.2) |
| 3 | ROS 2 + Gazebo, UR3, velocity control, soft limits with hysteresis | done |
| 4 | Real decoder → arm, closed loop, every stage + `/joint_states` logged; latency measured once | done under v3 (Gazebo S001 + S002, 2026-12-20); per-stage latency in `results/latency_gazebo/` |
| 5 | Mitigation stages trained on real out-of-fold decoder output (Butterworth reducer, learned model) | done under v3 for every subject and task |
| 6 | Experiments: RQ1 across subjects (offline twin, spot-checked in Gazebo), RQ2 ablation, RQ3 | done 2026-12-20: data collected, twin checked in Gazebo (S001, S002 executed; S002 imagined), RQ1 / RQ2 / RQ3 analysed (§6.1) |
| 7 | Technical report → poster → paper; public repo release | next |

**Order of work from here:**
1. S001 in Gazebo under v3: retrain the decoder and reducer, collect raw/reduced/learned sessions, evaluate. This replaces every pre-v3 S001 number.
2. Validate the twin against Gazebo again on the v3 S001 sessions, since the old validation used injected jitter.
3. Run S001–S010 through the twin, executed task, then imagined. Spot-check one more subject in Gazebo.
4. Scale to all 106 subjects for RQ1 (the twin takes about 5 minutes per subject).
5. RQ3 search, statistics, write-up.

**Status 2026-12-20.** Steps 1 to 5 are done except the write-up. Full record of every dataset: [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).

**§5.2 result (5-class vs per-task 3-class).** Per-task 3-class decoders beat the 5-class decoders within task in every group (balanced accuracy, executed / imagined: left/right 0.38 vs 0.61 and 0.23 vs 0.48; fists/feet 0.56 vs 0.66 and 0.41 vs 0.49; n = 106, paired Wilcoxon p < 1e-11). Most 5-class errors on left/right are cross-task (52 % / 62 % of cue windows called fists/feet). Rest false calls lean to fists/feet in both kinds of run, which looks more like class bias than run identity. All collected data uses the 5-class decoders; whether to keep them is open (see `NEXT_STEPS.md`). Figure: `docs/figures/fig_5class_vs_3class.png`.

### 6.1 Results (2026-12-20, offline twin, 106 subjects x 2 tasks)

**RQ1 (H1).** Across subjects, better decoders (Cohen's kappa) give more correct-direction movement (Spearman ρ +0.66) and higher direction precision (ρ +0.79). Latency and smoothness (SPARC, LDLJ) barely track decoder quality (ρ about 0). No knee is supported for any primary metric: the hinge model never beats a straight line by the ΔAIC ≤ −2 rule on the pooled data. Within each subject, across the 27 RQ3 decision-filter settings, higher filtered kappa goes with more correct direction (median ρ +0.83 executed, +0.65 imagined) and lower latency, but also with more false starts (+0.67, +0.62) and lower SPARC. Figures: `docs/figures/fig_rq1.png`, `docs/figures/fig_rq1_within.png`.

**RQ2 (H2).** Compared with raw decoder output, the decision filter cuts false starts (−1.0 / −4.0 per min executed / imagined; −1.2 / −3.1 on R02 sustained rest). The Butterworth command stage improves SPARC (+0.45 / +0.36) but adds latency (+0.22 / +0.05 s) and, in task runs, more false starts (+3.4 / +3.9 per min). The learned mitigator improves SPARC (+0.59 / +0.48) at about no latency cost (+0.00 / +0.15 s), but lowers correct direction (−4.8 / −8.3 points). Every stage lowers correct direction. Figure: `docs/figures/fig_rq2.png`; tables in `results/rq2_paper/`.

**RQ3 (H3).** 16 (executed) and 6 (imagined) pairs of decision-filter settings have indistinguishable decision accuracy but different false starts or SPARC (Bonferroni over 351 pairs), so accuracy alone does not predict motion quality.

**Twin vs Gazebo.** Primary metrics matched on S001 and S002 (executed) and S002 (imagined). Jerk and SPARC read lower in the twin, and learned-mitigator latency differs by up to 0.58 s. Details: `DATA_PROVENANCE.md`.

## 7. Statistics

- Across subjects: paired Wilcoxon signed-rank test, bootstrap 95% CI of the mean paired difference, and the count of subjects that improved. Holm correction across the three primary metrics.
- RQ1: per-subject operating points; fit a monotone (isotonic) or piecewise-linear curve; bootstrap the knee location over subjects.
- Effect sizes alongside p-values. With small n, lead with the CIs.

## 8. Risks and honest limits

- Healthy subjects, offline replay, simulated arm: no claims about patients or real-world assistive benefit.
- The learned mitigator is trained on the cue, so it partly *re-decodes*. Always report it as a decision-stage method and keep the command-only ablation as the like-for-like comparison to a filter.
- Gazebo's velocity-mode UR3 tracks commands almost perfectly (fitted lag about 0 ms), so measured and commanded metrics will be close. Say so; the simulator isn't adding realistic actuator dynamics.
- Without synthetic noise we lose control over the error rate. RQ1 depends on enough spread across real subjects, so check the distribution of decoder accuracy early (step 3 above).
- Novelty is narrow and depends on wording. Run the systematic literature search before writing "first".

## 9. Related work to cite and distinguish (unchanged from v2)

MindGrasp (Freer & Yang 2020, noise-free BCI arm simulation); Balasubramanian et al. 2012/2015 (SPARC, LDLJ); Saes et al. 2021 (SPARC validation); Song et al. 2022 and Kim et al. 2020 (asynchronous BCI, false activations: cite as settled); the shared-control BCI arm literature (we contribute measurement, not shared autonomy); Schalk et al. 2004 (BCI2000 / EEGMMIDB).
