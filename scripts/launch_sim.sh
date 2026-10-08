#!/usr/bin/env bash
# Terminal 1: start Gazebo + UR3. Click the play button in Gazebo after it opens.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
pkill -f "gz sim" 2>/dev/null || true
ros2 launch ur_simulation_gz ur_sim_control.launch.py \
  ur_type:=ur3 \
  initial_joint_controller:=joint_trajectory_controller "$@"
