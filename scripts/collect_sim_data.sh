#!/usr/bin/env bash
# Phase 6: log sessions of the SIMULATED UR3 driven by REAL PhysioNet EEGMMIDB EEG.
# No synthetic jitter is injected (pipeline v3): the jitter is the real
# decoder's own output (wrong classes, flicker, false activations during rest).
#
# One session = one PhysioNet run, replayed once (no loop), one condition. Before each session the arm is driven back to the same start pose.
# Everything is logged by sim_logger to runs/sim/<session_id>/ (streams.npz +
# manifest.json) and listed in runs/index.csv.
#
#   ./scripts/collect_sim_data.sh train   # training runs (1,3,5,7,9), condition raw,
#                                         # each block decoded by a decoder that never saw it
#   ./scripts/collect_sim_data.sh test    # held-out runs (11,13), conditions
#                                         # raw / reduced / learned (if trained)
#
# Env: SUBJECT (1)  SEEDS ("0" = repeat indices; the replay is deterministic, extra
#      repeats only capture Gazebo timing variation)  CONDITIONS (test default
#      "raw reduced learned")  RUNS (override the run list)  RUNS_DIR (default runs/)
#      DECISION_HZ (4)  CMD_HZ (50)  NOTES ("")  MODELS_DIR (models/; models/imagined for TASK=imagined)
# Real time: a 2-min run takes ~2.3 min. train ~ 10 min; test, 3 conditions ~ 15 min.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/jitter_common.sh"
SPLIT="${1:-}"
case "$SPLIT" in train|test) ;; *) echo "usage: $0 train|test"; exit 1;; esac
SEEDS="${SEEDS:-0}"
MITIGATOR="$MODELS_DIR/jitter_mitigator_S${S3}.json"
FOLD_MAP="$MODELS_DIR/folds/S${S3}_folds.json"
RUNS_DIR="${RUNS_DIR:-$REPO_DIR/runs}"   # RUNS_DIR=runs_smoke for a throwaway test
COLLECT_LOG="$RUNS_DIR/collect_log.txt"
mkdir -p "$RUNS_DIR/sim"

prepare
if [ "$SPLIT" = train ]; then
  CONDITIONS="${CONDITIONS:-raw}"
  if [ ! -f "$FOLD_MAP" ]; then
    echo "==> Training out-of-fold block decoders for the training runs (one time, ~10 s)"
    ros2 run bci_pipeline fold_decoders --subject "$SUBJECT" --model "$MODEL" \
      --data-dir "$REPO_DIR/data" --model-dir "$MODELS_DIR"
  fi
else
  CONDITIONS="${CONDITIONS:-raw reduced learned}"
fi
case " $CONDITIONS " in *" jittered "*) echo "condition 'jittered' was removed (no synthetic jitter since v3); use raw"; exit 1;; esac
if [[ " $CONDITIONS " == *" learned "* ]] && ! is_real_params "$MITIGATOR"; then
  echo "==> No real-data mitigator ($MITIGATOR missing or trained on synthetic jitter) - skipping 'learned'. Run ./scripts/train_mitigator.sh"
  CONDITIONS="${CONDITIONS//learned/}"
fi
if [ -z "${RUNS:-}" ]; then
  RUNS="$(python3 -c "import joblib; c = joblib.load('$MODEL')['config']; \
print(' '.join(map(str, c['${SPLIT}_runs'])))")"
fi
GIT="$(git -C "$REPO_DIR" rev-parse --short HEAD 2>/dev/null || true)"
[ -n "$(git -C "$REPO_DIR" status --porcelain 2>/dev/null)" ] && GIT="$GIT+dirty"

N_TOTAL=$(( $(wc -w <<<"$CONDITIONS") * $(wc -w <<<"$SEEDS") * $(wc -w <<<"$RUNS") ))
echo "==> $SPLIT: runs [$RUNS] x seeds [$SEEDS] x conditions [$CONDITIONS] = $N_TOTAL sessions"
echo "$(date -Is) START split=$SPLIT runs=[$RUNS] seeds=[$SEEDS] conditions=[$CONDITIONS] git=$GIT" >>"$COLLECT_LOG"

SESSION_PIDS=""
stop_session() {
  kill $SESSION_PIDS 2>/dev/null || true
  wait $SESSION_PIDS 2>/dev/null || true
  SESSION_PIDS=""
  "$REPO_DIR/scripts/stop_arm.sh" >/dev/null 2>&1 || true
}
trap 'echo; echo "Interrupted - stopping"; stop_session; echo "$(date -Is) INTERRUPTED" >>"$COLLECT_LOG"; exit 130' INT TERM

bg() { "$@" & SESSION_PIDS="$SESSION_PIDS $!"; }

K=0
for COND in $CONDITIONS; do
  for SEED_I in $SEEDS; do
    for RUN in $RUNS; do
      K=$((K + 1))
      SID="$(date +%Y%m%d-%H%M%S)_${SPLIT}_${COND}_R$(printf %02d "$RUN")_s${SEED_I}"
      OUT="$RUNS_DIR/sim/$SID"
      DEC_MODEL="$MODEL"; [ "$SPLIT" = train ] && DEC_MODEL="$FOLD_MAP"
      echo; echo "==> [$K/$N_TOTAL] $SID  (real decoder output, no injection)"

      timeout 40 ros2 run bci_pipeline home_arm >/dev/null 2>&1 || echo "   (home_arm timed out - continuing from current pose)"

      MANIFEST="$RUNS_DIR/sim/.manifest_$SID.json"
      python3 - "$SUBJECT" "$RUN" "$SEED_I" "$COND" "$SPLIT" "$DEC_MODEL" \
                 "$PARAMS" "$MITIGATOR" "$DECISION_HZ" "$CMD_HZ" "$GIT" "${NOTES:-}" >"$MANIFEST" <<'EOF'
import json, sys
a = sys.argv[1:]
print(json.dumps(dict(source='gazebo', pipeline_version=3, subject=int(a[0]), run=int(a[1]), seed=int(a[2]),
      condition=a[3], split=a[4], decoder_model=a[5],
      jitter_source='real_decoder_output', synthetic_jitter=False,
      dataset='PhysioNet EEGMMIDB v1.0.0',
      reducer_params=a[6] if a[3] == 'reduced' else '', mitigator_params=a[7] if a[3] == 'learned' else '',
      rates=dict(decision_hz=float(a[8]), cmd_hz=float(a[9])),
      git_commit=a[10], notes=a[11])))
EOF
      bg ros2 run bci_pipeline sim_logger --ros-args -p out_dir:="$OUT" \
         -p manifest_file:="$MANIFEST" -p stop_after_idle_s:=3.0
      LOGGER_PID=$!

      PROBS=/bci/probs
      if [ "$COND" = reduced ]; then
        bg ros2 run bci_pipeline jitter_filter --ros-args -p params_file:="$PARAMS"
        PROBS=/bci/probs_filtered
      fi
      case "$COND" in
        raw)      # mapper drives the controller directly; mirrored to /bci/cmd_clean for the log
                  bg ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
                     -r /bci/probs:=$PROBS -p mirror_topic:=/bci/cmd_clean ;;
        reduced)  bg ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
                     -r /bci/probs:=$PROBS -r /forward_velocity_controller/commands:=/bci/cmd_clean
                  bg ros2 run bci_pipeline jitter_reducer --ros-args -p params_file:="$PARAMS" \
                     -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ \
                     -p in_topic:=/bci/cmd_clean -p out_topic:=/forward_velocity_controller/commands ;;
        learned)  bg ros2 run bci_pipeline command_mapper --ros-args -p rate_hz:=$CMD_HZ \
                     -r /bci/probs:=$PROBS -r /forward_velocity_controller/commands:=/bci/cmd_clean
                  bg ros2 run bci_pipeline jitter_mitigator --ros-args -p params_file:="$MITIGATOR" \
                     -p cmd_hz:=$CMD_HZ -p decision_hz:=$DECISION_HZ \
                     -p in_topic:=/bci/cmd_clean -p out_topic:=/forward_velocity_controller/commands ;;
        *)        echo "unknown condition $COND (raw | reduced | learned)"; exit 1 ;;
      esac
      sleep 3   # let every node subscribe before the EEG starts

      DEC_ARGS=(-p subject:=$SUBJECT -p runs:="'$RUN'" -p loop:=false -p exit_when_done:=true
                -p rate_hz:=$DECISION_HZ -p data_dir:="$REPO_DIR/data" -p model_path:="$MODEL")
      [ "$SPLIT" = train ] && DEC_ARGS+=(-p fold_map:="$FOLD_MAP")
      ros2 run bci_pipeline eeg_decoder --ros-args "${DEC_ARGS[@]}" &
      DEC_PID=$!
      SESSION_PIDS="$SESSION_PIDS $DEC_PID"
      wait $DEC_PID || true
      # logger exits ~3 s after the last decision; give it up to 20 s to write
      for _ in $(seq 1 40); do kill -0 $LOGGER_PID 2>/dev/null || break; sleep 0.5; done
      stop_session
      rm -f "$MANIFEST"
      if [ -f "$OUT/manifest.json" ]; then
        SUMMARY=$(python3 -c "import json; m = json.load(open('$OUT/manifest.json')); \
print(f\"{m['duration_s']:.0f} s, decision acc {m['decision_acc']:.2f}, joint_states {m['n_messages'].get('js', 0)}, rtf {m.get('rtf') or float('nan'):.2f}\")")
        echo "   saved: $SUMMARY"
        echo "$(date -Is) OK   $SID  $SUMMARY" >>"$COLLECT_LOG"
      else
        echo "   WARNING: no log written for $SID"
        echo "$(date -Is) FAIL $SID  (no manifest)" >>"$COLLECT_LOG"
      fi
    done
  done
done
echo "$(date -Is) DONE split=$SPLIT" >>"$COLLECT_LOG"
echo; echo "Done: $N_TOTAL sessions in $RUNS_DIR/sim/ (log: $COLLECT_LOG)"
[ "$SPLIT" = train ] && echo "Next: ./scripts/train_mitigator.sh" || echo "Next: ./scripts/evaluate_sim.sh"
