#!/usr/bin/env bash
# Same as run_jitter.sh (REAL PhysioNet EEG + identical injected jitter), with the
# LEARNED mitigator (trained on sim logs) in place of the Butterworth reducer.
#
#   eeg_decoder --/bci/probs------------------------------------+
#   command_mapper -> jitter_injector --/bci/cmd_jittered--> jitter_mitigator --> UR3
#
# Usage: ./scripts/run_jitter_learned.sh [runs]     Env: as run_jitter.sh
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
RUNS="${1:-}"
MITIGATOR="$REPO_DIR/models/jitter_mitigator_S${S3}.json"
[ -f "$MITIGATOR" ] || { echo "No $MITIGATOR - run ./scripts/run_phase6.sh (or collect train + train_mitigator.sh)"; exit 1; }
prepare
start_decoder "$RUNS"
ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
  -r /forward_velocity_controller/commands:=/bci/cmd_clean &
PIDS="$PIDS $!"
start_injector /bci/cmd_jittered
ros2 run bci_pipeline jitter_mitigator --ros-args -p params_file:="$MITIGATOR" \
  -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ &
PIDS="$PIDS $!"
echo "Running REAL EEG S$SUBJECT + INJECTED JITTER + LEARNED MITIGATOR, seed $SEED  (Ctrl+C to stop)"
wait
