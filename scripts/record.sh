#!/usr/bin/env bash
# Record a run for later analysis. Run while run_eeg_pipeline.sh / run_raw.sh / run_reduced.sh / run_learned.sh is going.
# Usage: ./scripts/record.sh <name>   e.g. ./scripts/record.sh full_flicker03
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
NAME="${1:-run_$(date +%Y%m%d_%H%M%S)}"
mkdir -p "$REPO_DIR/bags"
ros2 bag record -o "$REPO_DIR/bags/$NAME" \
  /bci/probs /bci/probs_filtered /bci/true_label /bci/cmd_clean \
  /forward_velocity_controller/commands /joint_states
