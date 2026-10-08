#!/usr/bin/env bash
# Rebuild after editing node code.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
cd "$REPO_DIR"
colcon build --symlink-install
ros2 pkg executables bci_pipeline
