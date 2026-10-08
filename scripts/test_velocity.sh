#!/usr/bin/env bash
# Sanity check: spins the base slowly for 3 s, then stops.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
timeout 3 ros2 topic pub -r 50 /forward_velocity_controller/commands \
  std_msgs/msg/Float64MultiArray "{data: [0.2, 0, 0, 0, 0, 0]}" || true
"$(dirname "${BASH_SOURCE[0]}")/stop_arm.sh"
