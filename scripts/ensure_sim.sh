#!/usr/bin/env bash
# Make sure Gazebo + UR3 + forward_velocity_controller are up; start them if not.
# The sim keeps running in the background after your pipeline stops, so the
# next run starts instantly. Stop it with: pkill -f "gz sim"   (log: log/sim.log)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

if timeout 10 ros2 control list_controllers 2>/dev/null | grep -q "forward_velocity_controller.*active"; then
  echo "==> Sim + velocity controller already running"
  exit 0
fi

if ! pgrep -f "gz sim" >/dev/null; then
  mkdir -p "$REPO_DIR/log"
  echo "==> Starting Gazebo + UR3 in the background (log: log/sim.log)"
  setsid bash "$REPO_DIR/scripts/launch_sim.sh" >"$REPO_DIR/log/sim.log" 2>&1 < /dev/null &
fi

# Gazebo may start paused: press play for you via the world control service
echo "==> Waiting for the Gazebo world..."
SVC=""
for _ in $(seq 1 60); do
  SVC="$(gz service -l 2>/dev/null | grep -E '^/world/[^/]+/control$' | head -1 || true)"
  [ -n "$SVC" ] && break
  sleep 1
done
if [ -n "$SVC" ]; then
  gz service -s "$SVC" --reqtype gz.msgs.WorldControl --reptype gz.msgs.Boolean \
    --timeout 3000 --req 'pause: false' >/dev/null 2>&1 \
    && echo "==> Gazebo running ($SVC)" \
    || echo "==> Couldn't unpause automatically - click ▶ in Gazebo"
else
  echo "==> Gazebo world not found yet - if it opened paused, click ▶ (bottom-left)"
fi

bash "$REPO_DIR/scripts/spawn_controller.sh"
