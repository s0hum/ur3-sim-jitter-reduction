#!/usr/bin/env bash
# Same as run_jitter.sh (REAL PhysioNet EEG + identical injected jitter), but
# with the TRAINED jitter reducer mitigating it.
#
#   eeg_decoder -> jitter_filter -> command_mapper -> jitter_injector -> jitter_reducer -> UR3
#                  (decision stage:                    (same seed =       (command stage: gate +
#                   EMA + threshold                     same jitter)       low-pass at a fraction
#                   + dwell, trained)                                      of the decision Nyquist)
#
# Trained parameters come from models/jitter_reducer_S###.json (train_jitter_reducer.sh).
#
# Usage: ./scripts/run_jitter_reduced.sh [stages] [runs]
#   stages: both (default) | decision | command   - which reducer stages to run (ablation)
#   runs:   comma list of PhysioNet runs (default: decoder's held-out runs, 11,13)
# Env:   SUBJECT (1)  SPEED (1.0)  SEED (0)  DECISION_HZ (4)  CMD_HZ (50)
#        SIGMA TREMOR_AMP TREMOR_HZ SPURIOUS_PER_MIN SPURIOUS_S DROP_PROB  (override the jitter)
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

ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
  -r /bci/probs:=$PROBS -r /forward_velocity_controller/commands:=/bci/cmd_clean &
PIDS="$PIDS $!"

if [ "$STAGES" != decision ]; then
  start_injector /bci/cmd_jittered
  ros2 run bci_pipeline jitter_reducer --ros-args -p params_file:="$PARAMS" \
    -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ \
    -p in_topic:=/bci/cmd_jittered -p out_topic:=/forward_velocity_controller/commands &
  PIDS="$PIDS $!"
else
  start_injector /forward_velocity_controller/commands
fi

echo "Running REAL EEG S$SUBJECT + INJECTED JITTER + TRAINED REDUCER ($STAGES), seed $SEED  (Ctrl+C to stop)"
echo "Record it in another terminal: ./scripts/record.sh reduced_${STAGES}_seed$SEED"
wait
