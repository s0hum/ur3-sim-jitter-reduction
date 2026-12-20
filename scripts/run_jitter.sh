#!/usr/bin/env bash
# Drive the UR3 from REAL PhysioNet EEG with INJECTED JITTER and NO reduction.
#
#   eeg_decoder --/bci/probs--> command_mapper --/bci/cmd_clean--> jitter_injector --> UR3
#    (real EEG,                  50 Hz                              Gaussian, 4-6 Hz tremor,
#     4 Hz decisions)                                               spurious + dropped commands
#
# Starts Gazebo + the velocity controller if they aren't already running, and
# trains the decoder / reducer first if they don't exist yet.
#
# Usage: ./scripts/run_jitter.sh [runs]
#   runs: comma list of PhysioNet runs to replay (default: decoder's held-out runs, 11,13)
# Env:   SUBJECT (1)  SPEED (1.0 = real time)  SEED (0)  DECISION_HZ (4)  CMD_HZ (50)
#        SIGMA TREMOR_AMP TREMOR_HZ SPURIOUS_PER_MIN SPURIOUS_S DROP_PROB  (override the jitter)
#
# Then run ./scripts/run_jitter_reduced.sh with the same SEED: identical injected
# jitter, but with the trained reducer in the loop.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
RUNS="${1:-}"
prepare

start_decoder "$RUNS"
ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
  -r /forward_velocity_controller/commands:=/bci/cmd_clean &
PIDS="$PIDS $!"
start_injector /forward_velocity_controller/commands

echo "Running REAL EEG S$SUBJECT + INJECTED JITTER (no reduction), seed $SEED  (Ctrl+C to stop)"
echo "Record it in another terminal: ./scripts/record.sh jitter_seed$SEED"
wait
