#!/usr/bin/env bash
# Same as run_raw.sh (REAL PhysioNet EEG), with the TRAINED reducer in the loop.
#
#   eeg_decoder -> jitter_filter -> command_mapper --/bci/cmd_clean--> jitter_reducer -> UR3
#                  (decision stage:                                     (command stage: gate +
#                   EMA + threshold + dwell)                             low-pass at a fraction
#                                                                         of the decision Nyquist)
#
# Trained parameters come from models/jitter_reducer_S###.json
# (train_jitter_reducer.sh), fit on real out-of-fold decoder output.
#
# Usage: ./scripts/run_reduced.sh [stages] [runs]
#   stages: both (default) | decision | command   - which reducer stages to run (ablation)
#   runs:   comma list of PhysioNet runs (default: decoder's held-out runs, 11,13)
# Env:   SUBJECT (1)  SPEED (1.0)  DECISION_HZ (4)  CMD_HZ (50)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
STAGES="${1:-both}"
RUNS="${2:-}"
case "$STAGES" in both|decision|command) ;; *) echo "stages must be both|decision|command"; exit 1;; esac
prepare

start_decoder "$RUNS"

PROBS=/bci/probs
if [ "$STAGES" != command ]; then
  ros2 run bci_pipeline jitter_filter --ros-args -p params_file:="$PARAMS" &
  PIDS="$PIDS $!"
  PROBS=/bci/probs_filtered
fi

if [ "$STAGES" != decision ]; then
  ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
    -r /bci/probs:=$PROBS -r /forward_velocity_controller/commands:=/bci/cmd_clean &
  PIDS="$PIDS $!"
  ros2 run bci_pipeline jitter_reducer --ros-args -p params_file:="$PARAMS" \
    -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ \
    -p in_topic:=/bci/cmd_clean -p out_topic:=/forward_velocity_controller/commands &
  PIDS="$PIDS $!"
else
  ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
    -r /bci/probs:=$PROBS -p mirror_topic:=/bci/cmd_clean &
  PIDS="$PIDS $!"
fi

echo "Running REAL EEG S$SUBJECT + TRAINED REDUCER ($STAGES)  (Ctrl+C to stop)"
wait
