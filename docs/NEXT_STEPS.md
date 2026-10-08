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
- [ ] Real decoder: train CSP+LDA / Riemannian / EEGNet offline on PhysioNet or BCI IV 2a
- [ ] `eeg_stream_node` (replay a dataset in real time) + `preprocessing_node` (causal 8–30 Hz bandpass, notch, sliding windows) + `decoder_node`, publishing the same `/bci/probs` topic so nothing downstream changes
- [ ] Repeat the filter comparison on real decoder output
- [ ] Optional: MoveIt Servo for Cartesian demo (note: Servo has its own smoothing, so don't use it for the measurements)
- [ ] Optional: live EEG via LSL / BrainFlow

## Notes / design decisions
- Mapper republishes at a fixed 50 Hz no matter how often decisions arrive (4 Hz). That's what turns a jumpy decision stream into a regular command stream.
- Measurements use the direct velocity controller, not MoveIt Servo, so the only smoothing is ours.
- Decoder output is the full probability vector, not just a label, so the filter can use confidence.
