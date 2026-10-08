#!/usr/bin/env bash
# Terminal 2 (after clicking play in Gazebo): load the velocity controller.
# Needed every time the sim is relaunched.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

echo "Waiting for joint_state_broadcaster to be active (did you click play in Gazebo?)"
until ros2 control list_controllers 2>/dev/null | grep -q "joint_state_broadcaster.*active"; do
  sleep 1
done

if ros2 control list_controllers | grep -q "forward_velocity_controller.*active"; then
  echo "forward_velocity_controller already active"
else
  ros2 run controller_manager spawner forward_velocity_controller \
    -p "$REPO_DIR/config/fwd_vel.yaml"
fi
ros2 control list_controllers
