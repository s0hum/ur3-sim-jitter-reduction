# Sourced by the other scripts.
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ROS_DISTRO_NAME="${ROS_DISTRO_NAME:-lyrical}"
# setup.bash files reference unset vars
set +u
source "/opt/ros/${ROS_DISTRO_NAME}/setup.bash"
if [ -f "$REPO_DIR/install/setup.bash" ]; then source "$REPO_DIR/install/setup.bash"; fi
