# ROS 2 cheatsheet (commands used in this project)

## Concepts in one line each
- **Node**: one running program (e.g. `jitter_filter`).
- **Topic**: named channel nodes publish/subscribe on (e.g. `/bci/probs`).
- **Message**: typed data on a topic (e.g. `std_msgs/Float32MultiArray`).
- **Parameter**: per-node setting set at launch (`-p mode:=full`).
- **Remap**: rename a topic for one node (`-r /bci/probs:=/bci/probs_filtered`).
- **Controller** (ros2_control): turns command topics into joint motion inside the sim.

## Environment
```bash
source /opt/ros/lyrical/setup.bash
source ~/ur3-sim-jitter-reduction/install/setup.bash
```

## Inspect
```bash
ros2 node list
ros2 topic list
ros2 topic echo /bci/probs_filtered
ros2 topic hz /forward_velocity_controller/commands   # should be ~50 Hz
ros2 topic info /bci/probs -v                         # who publishes/subscribes
ros2 param list /jitter_filter
ros2 param set /jitter_filter dwell_k 5               # change live
```

## Controllers
```bash
ros2 control list_controllers
ros2 control list_controller_types
ros2 control list_hardware_interfaces
ros2 run controller_manager spawner forward_velocity_controller -p config/fwd_vel.yaml
ros2 control switch_controllers --deactivate joint_trajectory_controller --activate forward_velocity_controller
```

## Move the arm by hand
```bash
# velocity (base spins)
ros2 topic pub -r 50 /forward_velocity_controller/commands std_msgs/msg/Float64MultiArray "{data: [0.2,0,0,0,0,0]}"
# stop
ros2 topic pub --once /forward_velocity_controller/commands std_msgs/msg/Float64MultiArray "{data: [0,0,0,0,0,0]}"
# pose (only when joint_trajectory_controller is active)
ros2 topic pub --once /joint_trajectory_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory "{
  joint_names: [shoulder_pan_joint, shoulder_lift_joint, elbow_joint, wrist_1_joint, wrist_2_joint, wrist_3_joint],
  points: [{positions: [0.8, -1.57, 1.0, -1.0, -1.57, 0.0], time_from_start: {sec: 3}}]}"
```

## Build
```bash
cd ~/ur3-sim-jitter-reduction
colcon build --symlink-install
source install/setup.bash
ros2 pkg executables bci_pipeline
```
`--symlink-install` means edits to the .py files take effect without rebuilding; adding a new node to `setup.py` does need a rebuild.

## Record / replay
```bash
ros2 bag record -o bags/name /bci/probs /bci/probs_filtered /forward_velocity_controller/commands /joint_states
ros2 bag info bags/name
ros2 bag play bags/name
```

## Kill everything
```bash
pkill -f "gz sim"; pkill -f ros2
```
