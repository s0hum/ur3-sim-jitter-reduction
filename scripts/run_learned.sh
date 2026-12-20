#!/usr/bin/env bash
# Same as run_raw.sh (REAL PhysioNet EEG), with the LEARNED mitigator (trained
# on real-data sim logs, ./scripts/run_phase6.sh) in place of the reducer.
#
#   eeg_decoder --/bci/probs---------------------------+
#   command_mapper --/bci/cmd_clean--> jitter_mitigator --> UR3
#
# Usage: ./scripts/run_learned.sh [runs]     Env: as run_raw.sh
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
RUNS="${1:-}"
MITIGATOR="$REPO_DIR/models/jitter_mitigator_S${S3}.json"
is_real_params "$MITIGATOR" || { echo "No real-data mitigator at $MITIGATOR (missing, or trained on synthetic jitter). Run ./scripts/run_phase6.sh"; exit 1; }
prepare
start_decoder "$RUNS"
ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
  -r /forward_velocity_controller/commands:=/bci/cmd_clean &
PIDS="$PIDS $!"
ros2 run bci_pipeline jitter_mitigator --ros-args -p params_file:="$MITIGATOR" \
  -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ -p in_topic:=/bci/cmd_clean &
PIDS="$PIDS $!"
echo "Running REAL EEG S$SUBJECT + LEARNED MITIGATOR  (Ctrl+C to stop)"
wait
