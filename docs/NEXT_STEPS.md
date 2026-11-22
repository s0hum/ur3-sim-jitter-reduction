# Roadmap

Build order: arm moves → fake decoder drives it → real EEG replay → measure filter on vs. off → (optional) live EEG.

- [x] UR3 in Gazebo on ROS 2 Lyrical
- [x] Velocity control working (`config/fwd_vel.yaml`)
- [x] `fake_decoder` → `command_mapper` moves the arm
- [x] `jitter_filter` with none / ema / vote / full modes
- [ ] **Metrics script**: read a bag and compute
  - decision switching rate (label changes per minute)
  - false movement during "rest" periods
  - latency from scripted intent change to arm response
  - jerk (RMS / peak) and SPARC smoothness from `/joint_states`
- [ ] Sweep: each filter mode × flicker {0.0, 0.1, 0.2, 0.3, 0.4}, several runs each; plot smoothness vs. latency
- [ ] Add header timestamps to messages (custom msg package) so latency can be measured per stage
- [x] All 14 PhysioNet S001 runs downloaded; 5-class (left / right / fists / feet / rest) CSP+LDA — `train_decoder --task real|imagined|both`, last run of each task held out
- [x] Mapper: fists/feet drive shoulder lift up/down; soft joint limits from `/joint_states`
- [x] `eeg_decoder` node: real-time replay of a playlist of runs + causal 8–30 Hz / 60 Hz notch + 2 s sliding window → `/bci/probs`; publishes `/bci/true_label` (stream/preprocess/decode kept in one node for now; split later if latency per stage is needed)
- [x] Jitter injection node (Gaussian, 4–6 Hz tremor at the 50 Hz command level, spurious + dropped commands), seeded so runs are matched
- [x] Trained jitter reducer (decision stage + command gate/low-pass, cutoff as a fraction of the decision Nyquist), tuned on out-of-fold real decoder output, evaluated on held-out R11/R13 → `results/jitter_reducer_S001.md`
- [x] `run_jitter.sh` / `run_jitter_reduced.sh` (+ `decision` / `command` ablations)
- [ ] Bag-based metrics on `/joint_states` (the offline numbers are on commanded velocity); compare to `results/`
- [ ] Error-propagation sweep (RQ1): reuse `jitter_core` + `train_reducer.simulate` with a synthetic decoder at accuracy p / FP rate f
- [ ] Check real accuracy on your machine (`setup_eeg.sh` output) and log it; compare real vs imagined
- [ ] Known confound: left/right and fists/feet come from different runs, so the decoder can partly learn run-to-run drift instead of movement. Check with per-task 3-class models
- [ ] Repeat the filter comparison on real decoder output (now possible: `true_label` gives ground truth for false-movement-during-rest)
- [ ] Window-length sweep (1.0 / 1.5 / 2.0 s): decoder latency vs. accuracy
- [ ] More subjects (skip S088, S092, S100); Riemannian / EEGNet only if time allows (EEGNet is first on the cut list)
- [ ] Optional: MoveIt Servo for Cartesian demo (note: Servo has its own smoothing, so don't use it for the measurements)
- [ ] Optional: live EEG via LSL / BrainFlow

## Notes / design decisions
- Mapper republishes at a fixed 50 Hz no matter how often decisions arrive (4 Hz). That's what turns a jumpy decision stream into a regular command stream.
- Measurements use the direct velocity controller, not MoveIt Servo, so the only smoothing is ours.
- Decoder output is the full probability vector, not just a label, so the filter can use confidence.
