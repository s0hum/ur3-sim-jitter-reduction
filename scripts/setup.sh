#!/usr/bin/env bash
# One-time setup: installs ROS packages and builds this workspace.
set -eo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
D="${ROS_DISTRO_NAME:-lyrical}"

echo "==> Installing ROS 2 ${D} packages"
sudo apt update
sudo apt install -y \
  ros-${D}-ur \
  ros-${D}-ur-simulation-gz \
  ros-${D}-ros-gz \
  ros-${D}-gz-ros2-control \
  ros-${D}-ros2controlcli \
  ros-${D}-ros2-controllers \
  python3-colcon-common-extensions

echo "==> Making sure all ROS packages are on the same release (avoids 'undefined symbol' errors)"
sudo apt full-upgrade -y

echo "==> Making new terminals source ROS ${D}"
sed -i '/\/opt\/ros\/humble\/setup.bash/d' ~/.bashrc
grep -q "/opt/ros/${D}/setup.bash" ~/.bashrc || echo "source /opt/ros/${D}/setup.bash" >> ~/.bashrc

echo "==> Building workspace"
set +u; source "/opt/ros/${D}/setup.bash"; set -u
cd "$REPO_DIR"
rm -rf build install log
colcon build --symlink-install

echo
echo "Done. If apt upgraded system/graphics packages, reboot before launching Gazebo."
echo "Next: ./scripts/launch_sim.sh"
