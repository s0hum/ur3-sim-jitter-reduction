# ur3-sim-jitter-reduction

Simulated UR3 arm (ROS 2 Lyrical + Gazebo) driven by a BCI-style command pipeline, used to study **jitter reduction**: how smoothing the decoder's output changes how smoothly the arm moves.

Right now the "brain" is a fake decoder that emits scripted left / right / rest guesses with adjustable flicker. Real EEG decoding (PhysioNet / BCI Competition IV 2a replay) plugs into the same topic later.

## Pipeline

```
fake_decoder ──/bci/probs──► jitter_filter ──/bci/probs_filtered──► command_mapper ──/forward_velocity_controller/commands──► UR3 (Gazebo)
   4 Hz                       none|ema|vote|full                       50 Hz, optional rate limit                               /joint_states
```

| Node | Does | Key params |
|---|---|---|
| `fake_decoder` | Publishes `[p_left, p_right, p_rest]` at 4 Hz from a looping script (rest 3 s, left 5 s, rest 3 s, right 5 s), with random wrong guesses | `flicker` (0–1), `rate_hz` |
| `jitter_filter` | Smooths the probabilities before they reach the mapper | `mode` = `none` / `ema` / `vote` / `full`, `alpha`, `vote_n`, `threshold`, `dwell_k` |
| `command_mapper` | Picks the top class → base joint velocity (left = +, right = −, rest = 0), republished at a steady 50 Hz | `speed`, `rate_hz`, `max_accel` (0 = off), `timeout_s` |

Filter modes:
- `none` — passthrough (baseline)
- `ema` — exponential moving average of probabilities (`alpha`: higher = faster, jumpier)
- `vote` — majority vote over the last `vote_n` decisions
- `full` — EMA + confidence threshold (below `threshold` → rest) + dwell (a class must win `dwell_k` times in a row before the arm switches)

All messages are `std_msgs/Float32MultiArray` (decoder/filter) and `std_msgs/Float64MultiArray` (6 joint velocities to the controller).

## Repo layout

```
config/fwd_vel.yaml          velocity controller definition (see Troubleshooting for why)
scripts/setup.sh             one-time install + build
scripts/build.sh             rebuild after editing code
scripts/launch_sim.sh        terminal 1: Gazebo + UR3
scripts/spawn_controller.sh  terminal 2: load velocity controller (every sim launch)
scripts/test_velocity.sh     spin base 3 s to confirm control works
scripts/run_pipeline.sh      run decoder → filter → mapper
scripts/record.sh            ros2 bag record a run into bags/
scripts/stop_arm.sh          send zero velocity
src/bci_pipeline/            ROS 2 Python package with the three nodes
docs/TROUBLESHOOTING.md      every error hit during setup and the fix
docs/ROS2_CHEATSHEET.md      commands used most often
docs/NEXT_STEPS.md           roadmap
```

## Quick start

Tested on Ubuntu with ROS 2 **Lyrical**.

**First time only:**
```bash
git clone https://github.com/s0hum/ur3-sim-jitter-reduction.git ~/ur3-sim-jitter-reduction
cd ~/ur3-sim-jitter-reduction
./scripts/setup.sh
sudo reboot          # if setup upgraded graphics/system packages
```

**Every session:**

Terminal 1:
```bash
cd ~/ur3-sim-jitter-reduction
./scripts/launch_sim.sh
```
Gazebo opens → **click ▶ (bottom-left)**. Nothing moves until you do.

Terminal 2:
```bash
cd ~/ur3-sim-jitter-reduction
./scripts/spawn_controller.sh      # waits for the sim, then loads the velocity controller
./scripts/test_velocity.sh         # optional: base spins 3 s
./scripts/run_pipeline.sh full 0.3 # mode, flicker
```
Ctrl+C stops the nodes and the arm.

## Comparing filters

```bash
./scripts/run_pipeline.sh none 0.3        # baseline: jerks on every flicker
./scripts/run_pipeline.sh ema  0.3
./scripts/run_pipeline.sh vote 0.3
./scripts/run_pipeline.sh full 0.3
./scripts/run_pipeline.sh none 0.3 0.5    # rate limiter only (max_accel 0.5 rad/s²)
DWELL_K=5 THRESHOLD=0.6 ./scripts/run_pipeline.sh full 0.4
```

Record a run (terminal 3, while the pipeline runs):
```bash
./scripts/record.sh full_flicker03
```
Bags go to `bags/` (git-ignored).

## Running nodes by hand

```bash
source /opt/ros/lyrical/setup.bash
source ~/ur3-sim-jitter-reduction/install/setup.bash
ros2 run bci_pipeline fake_decoder --ros-args -p flicker:=0.3
ros2 run bci_pipeline jitter_filter --ros-args -p mode:=full
ros2 run bci_pipeline command_mapper --ros-args -r /bci/probs:=/bci/probs_filtered
```
`-r /bci/probs:=/bci/probs_filtered` makes the mapper listen to the filter. Drop the filter node and the `-r` to drive the mapper straight from the decoder.

## Project context

Part of an EEG motor-imagery BCI project with Dr. Anirban Chakraborty (MSU): decode imagined movement from EEG, drive a simulated UR3, and measure how much post-decoding smoothing reduces jitter vs. how much delay it adds.
