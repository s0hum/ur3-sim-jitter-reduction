# Roadmap

> **2026-12-20: data collection complete.** Every dataset, the code version that made it, and its status is in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). Twin checked against Gazebo on S001 and S002 (executed task) and on S002 (imagined task). Analysis done: RQ1 (`results/rq1/`, `results/rq1_within/`), RQ2 tables (`results/rq2_paper/`), RQ3 candidates (`results/twin_rq3*/`). All 106 subjects, executed and imagined: closed-loop raw / reduced / learned, RQ2 ablation (decision only, command only), R02 sustained-rest test, RQ3 decision-filter sweep, 5-class vs 3-class confound check, per-stage latency, PSD figure. Open decision: keep the 5-class decoders (report the cross-task confusion as a limitation) or switch to per-task decoders; see "Open items" at the end.
>
> **2026-12-18: pipeline v3, no synthetic jitter.** Training and evaluation now use only real PhysioNet EEGMMIDB decoder output. The jitter injector, the scripted fake decoder and every "jittered" condition are removed. Trained files and sim sessions from before v3 are refused or skipped. **All S001 numbers below marked (pre-v3) were measured with injected jitter and are superseded**: re-run S001 in Gazebo under v3 (`./scripts/run_phase6.sh`). Plan: `docs/RESEARCH_PLAN_v3.md`.

Build order: arm moves → fake decoder drives it → real EEG replay → measure filter on vs. off → (optional) live EEG.

- [x] UR3 in Gazebo on ROS 2 Lyrical
- [x] Velocity control working (`config/fwd_vel.yaml`)
- [x] `fake_decoder` → `command_mapper` moves the arm (fake decoder removed in v3: real EEG only)
- [x] `jitter_filter` with none / ema / vote / full modes
- [x] **Metrics script** (done via `sim_logger` + `evaluate_sim`): read a bag and compute
  - decision switching rate (label changes per minute)
  - false movement during "rest" periods
  - latency from scripted intent change to arm response
  - jerk (RMS / peak) and SPARC smoothness from `/joint_states`
- [ ] ~~Sweep over synthetic flicker~~ → replaced by the real-data sweep: filter mode × subject × task, smoothness vs. latency
- [x] ~~Add header timestamps to messages~~ per-stage latency measured from logger arrival times instead (`scripts/stage_latency.py` -> `results/latency_gazebo/`)
- [x] All 14 PhysioNet S001 runs downloaded; 5-class (left / right / fists / feet / rest) CSP+LDA — `train_decoder --task real|imagined|both`, last run of each task held out
- [x] Mapper: fists/feet drive shoulder lift up/down; soft joint limits from `/joint_states`
- [x] `eeg_decoder` node: real-time replay of a playlist of runs + causal 8–30 Hz / 60 Hz notch + 2 s sliding window → `/bci/probs`; publishes `/bci/true_label` (stream/preprocess/decode kept in one node for now; split later if latency per stage is needed)
- [x] ~~Jitter injection node~~ (removed in v3: synthetic jitter isn't used any more)
- [x] Trained jitter reducer (decision stage + command gate/low-pass, cutoff as a fraction of the decision Nyquist), tuned on out-of-fold real decoder output, evaluated on held-out R11/R13 → `results/jitter_reducer_S001.md` (v3: retrained on real decoder output, no injection)
- [x] `run_raw.sh` / `run_reduced.sh` (+ `decision` / `command` ablations) / `run_learned.sh` (renamed from run_jitter*.sh in v3)
- [x] **Phase 6 code: sim-in-the-loop data + learned mitigator** (see README "Phase 6"). `sim_logger` logs every stage + `/joint_states` per session to `runs/sim/`; `collect_sim_data.sh` replays PhysioNet runs one at a time (training runs through blocked out-of-fold decoders, `fold_decoders`), homes the arm first, logs to `runs/index.csv` + `runs/collect_log.txt`; `train_mitigator` learns a decoder from the logs (probs + jittered-command history → intended class, arm response identified from `/joint_states`); `jitter_mitigator` node runs it live; `evaluate_sim` scores measured joint velocity → `results/sim_mitigation_S001.md`. Verified end to end on the offline twin (`results/twin/`) and with mock-ROS tests; **not yet run in Gazebo**
- [x] First Gazebo run (2026-12-18, 22 sessions) found a bug: only `command_mapper` enforced the soft limits, so injected spurious commands, the reducer and the mitigator drove the arm past them (outside the limits 13-26 % of the run when jittered, ~64 % with the reducer, up to 79 % with the learned mitigator, lift pinned at +0.43 rad). Fixed: the node that publishes to the controller now enforces the limits (`ros_util.SoftLimitGuard`), `evaluate_sim` reports "outside soft limits %", and sessions are versioned (`pipeline_version` 2) so the invalid v1 sessions are skipped
- [x] 5-min smoke test (R11, jittered + learned) with the fix: logging OK, arm stayed inside its limits, but false starts doubled (27 -> 57/min) because a joint parked exactly on a limit flickered across it and the mapper toggled the command on/off. Fixed with hysteresis (`jitter_core.SoftLimiter`: latched until 0.05 rad back inside), used by the mapper, the controller-facing guard and the twin. Also seen: in velocity mode the Gazebo arm tracks the command almost exactly (fitted lag ~0 ms, R² 0.999 once it stays inside its limits), so measured ≈ commanded metrics
- [x] (pre-v3) **Gazebo run with both fixes (2026-12-18, 22 sessions, RTF ~0.94, 0 % outside limits)** → `results/sim_mitigation_S001.md`. Measured joint velocity, mean of 2 seeds × runs 11 + 13:

  | | NRMSE ↓ | correct dir % ↑ | false starts/min ↓ | latency s ↓ | SPARC ↑ |
  |---|---|---|---|---|---|
  | jittered | 0.897 | 18.0 | 22.0 | 2.08 | −3.81 |
  | Butterworth + decision filter | 0.814 | 15.7 | 9.3 | 2.69 | −2.76 |
  | learned mitigator | 0.766 | 19.5 | 12.2 | 1.40 | −2.37 |
- [x] (pre-v3) **Fair comparison + trial statistics** (`compare_stages` → `results/sim_stats_S001.md`). Re-tuning the Butterworth reducer on the same Gazebo training logs picks the Phase 5 values again (gate 0 s, 0.35 × decision Nyquist), so the comparison was already fair. Over 30 cue trials (paired, 95 % bootstrap CI), learned vs Butterworth is clearly better only on **latency (−1.6 s [−2.3, −0.9], 10 trials where both reached the cue)**; NRMSE (−0.04 [−0.13, +0.04]), correct direction (+3.8 pts [−7, +15]) and jerk overlap zero, and false starts lean worse (+0.27 per trial [−0.05, +0.58]). Both stages clearly beat no mitigation on NRMSE, false starts and jerk; Butterworth clearly *adds* 0.7 s latency
- [x] (pre-v3) **Where the learned gain comes from** (offline ablation on identical jitter): reading the decoder probabilities is what helps (probs-only: 28 % correct, 0.9 s latency). The command-only learned filter, the true like-for-like rival to Butterworth, is smoother and faster but moves the arm less (11.9 vs 14.8 % correct). So report the learned model as a **decision-stage** mitigation, not a better jitter filter
- [x] (pre-v3) **Offline twin validated against Gazebo on S001** (arm fitted from Gazebo logs: delay 0, tau 10 ms): NRMSE within 0.01, correct direction within 1 pt, false starts within 1/min, latency within 0.2 s, same ranking; only jerk reads ~25 % lower (no sensor noise). Gazebo's velocity-mode arm tracks commands almost exactly, which is why
- [x] **v3: re-run S001 in Gazebo on real decoder output** (2026-12-20, code `cd2cf10`; the 2026-12-18 run used older code and was moved to `runs/sim_old_code/`). Twin ≈ Gazebo re-checked on the v3 sessions: matched on S001 and S002 when each sim trains its own mitigator; largest gap is learned latency (up to 0.46 s); jerk/SPARC read lower in the twin
- [x] **More subjects** (done: all 106, executed and imagined, `results/twin_subjects*/`). `./scripts/run_subjects_twin.sh` → S001–S010 through the twin, ~5 min each, no Gazebo → `results/twin_subjects/summary.md` (subject = unit, Wilcoxon + bootstrap CI). Twin sessions go to `runs_twin/`, twin models to `models/twin/`; Gazebo data untouched
- [x] Spot-check one more subject in Gazebo (S002, 2026-12-20, matched the twin): `SUBJECT=2 ./scripts/run_phase6.sh` (after the twin run has trained S002's decoder + reducer), then compare to `results/twin_subjects/S002/`
- [ ] Claims this supports (sim only, check against the claim limits): a sim-in-the-loop testbed that logs arm state; Butterworth trades ~0.7 s latency for smoothness; a decision-stage learned model removes that latency penalty. Not supported yet: that the learned model is more *accurate* than Butterworth
- [ ] Seeds are now repeat indices only (the replay is deterministic). More subjects or runs is what adds information
- [ ] Watch for: the learned model is trained on the true cue, so it partly *re-decodes* (learns the decoder's cross-task confusions). Report it as a decoder-side mitigation, separately from the pure command filter
- [ ] NRMSE rewards a still arm (the command-only ablation scores best NRMSE by barely moving). Lead with correct-direction %, false starts/min and latency alongside NRMSE
- [x] Bag-based metrics on `/joint_states`: done via `sim_logger` + `evaluate_sim` instead of rosbag (bags still work with `record.sh`)
- [x] Error-propagation data (RQ1), REAL data, collected (106 subjects x 2 tasks, plus the RQ3 sweep as extra operating points); curve fitting still to do: one operating point per subject × task (× window length), decoder accuracy / FP-per-min vs. measured motion metrics (no synthetic decoder)
- [x] R02 (eyes-closed baseline) used as a test-only sustained-rest run for false activations/min (`scripts/run_r02_twin.sh` -> `results/twin_r02*/`; caveat: eyes closed, decoder rest training is eyes open)
- [x] Real accuracy logged for every subject and both tasks (`runs_twin*/index.csv`, decision_acc)
- [x] Known confound checked with per-task 3-class models (`scripts/confound_check.py` -> `results/confound_check*/`, figure `docs/figures/fig_5class_vs_3class.png`): 3-class beats 5-class within task in every group; the 5-class decoder labels 52 % / 62 % of left/right cues as fists/feet; rest false calls lean to fists/feet in both kinds of run (class bias more than run identity)
- [x] Repeat the filter comparison on real decoder output with ground truth: `evaluate_sim` (closed loop, measured) once Gazebo sessions exist
- [ ] Window-length sweep (1.0 / 1.5 / 2.0 s): decoder latency vs. accuracy (cut for now; optional)
- [x] More subjects (106; S088, S092, S100 skipped). Riemannian / EEGNet: cut
- [ ] Optional: MoveIt Servo for Cartesian demo (note: Servo has its own smoothing, so don't use it for the measurements)
- [ ] Optional: live EEG via LSL / BrainFlow

## Notes / design decisions
- Phase 6 sessions are one PhysioNet run each, no looping, arm homed to pan 0 / lift −1.57 first, so raw / reduced / learned start from the same pose and the soft limits bite at comparable places. No injection (v3): every condition gets identical real decoder output.
- Soft limits matter in the sim: the lift joint has ~0.8 rad each way, so 2.6 s of continuous fists/feet saturates it. The offline Phase 5 numbers didn't model this; the logged sessions do.
- Training sessions use blocked out-of-fold decoders (4 blocks per run, guard gap), the same scheme `train_reducer` used. Leave-one-RUN-out was tried first and rejected: with R03 held out, ~60 % of its decisions came out as "fists" (run-drift confound), an error pattern the test decoder doesn't have.
- Twin sessions (`sim_twin`) are for testing code only; `train_mitigator` / `evaluate_sim` refuse to mix twin and Gazebo sessions, and twin reports carry a banner.
- Mapper republishes at a fixed 50 Hz no matter how often decisions arrive (4 Hz). That's what turns a jumpy decision stream into a regular command stream.
- Measurements use the direct velocity controller, not MoveIt Servo, so the only smoothing is ours.
- Decoder output is the full probability vector, not just a label, so the filter can use confidence.

## Open items (after data collection, 2026-12-20)

- [ ] **Decide with Dr. Chakraborty:** keep the 5-class decoders and report the cross-task confusion as a limitation (no re-collection), or switch to per-task decoders (needs a task-mode switch in the arm design and re-running everything, 10+ hours).
- [x] One imagined-task subject in Gazebo: S002, 2026-12-20 (`TASK=imagined SUBJECT=2 ./scripts/run_phase6.sh` -> `results/gazebo_imagined/`). Matched the twin on the primary metrics; learned latency again differs most (0.93 vs 0.35 s, few trials).
- [ ] Optional: per-task 3-class decoders as extra RQ1 operating points.
- [x] Analysis: RQ1 curve fit and knee bootstrap (`scripts/rq1_analysis.py` -> `results/rq1/`), RQ1 within subjects (`scripts/rq1_within.py` -> `results/rq1_within/`), RQ2 tables and figure (`scripts/rq2_tables.py` -> `results/rq2_paper/`), RQ3 candidates (`results/twin_rq3*/`). Figures copied to `docs/figures/`.
- [ ] Write-up: technical report, then poster and paper. Limitations to include: twin vs Gazebo (jerk/SPARC, learned latency), eyes-closed R02, 5-class confound, imagined reducer fallbacks in about 39 subjects.
- [ ] Before every new run: commit first and check `git status --short` is empty (untracked files also tag sessions `+dirty`).
