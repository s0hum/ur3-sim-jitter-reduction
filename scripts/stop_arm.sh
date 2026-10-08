#!/usr/bin/env bash
# Send zero velocity. The controller holds the last command, so use this after stopping nodes.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
ros2 topic pub --once /forward_velocity_controller/commands \
  std_msgs/msg/Float64MultiArray "{data: [0, 0, 0, 0, 0, 0]}"
