#!/usr/bin/env bash
# Drive the UR3 in Gazebo from REAL PhysioNet EEG with NO mitigation.
#
#   eeg_decoder --/bci/probs--> command_mapper --> UR3
#    (real EEG,                  50 Hz, soft limits
#     4 Hz decisions)            (also mirrored to /bci/cmd_clean)
#
# The jitter you see is the real decoder's (wrong classes, flicker, false
# activations during rest). Nothing synthetic is injected.
#
# Starts Gazebo + the velocity controller if they aren't already running, and
# trains the decoder / reducer first if they don't exist yet.
#
# Usage: ./scripts/run_raw.sh [runs]
#   runs: comma list of PhysioNet runs to replay (default: decoder's held-out runs, 11,13)
# Env:   SUBJECT (1)  SPEED (1.0 = real time)  DECISION_HZ (4)  CMD_HZ (50)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
RUNS="${1:-}"
prepare

start_decoder "$RUNS"
ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
  -p mirror_topic:=/bci/cmd_clean &
PIDS="$PIDS $!"

echo "Running REAL EEG S$SUBJECT -> UR3, raw decoder output, no mitigation  (Ctrl+C to stop)"
echo "Watch the decoder vs the cue in another terminal: ./scripts/watch_decoder.sh"
wait
