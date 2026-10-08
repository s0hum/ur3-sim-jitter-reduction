# Troubleshooting

Every problem hit while getting this running on ROS 2 Lyrical, in the order they showed up.

## `bash: /opt/ros/humble/setup.bash: No such file or directory`
`~/.bashrc` still sources Humble. Fix:
```bash
sed -i '/humble/d' ~/.bashrc
echo "source /opt/ros/lyrical/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## RViz: links show "No transform from [shoulder_link] to [base_link]"
Fixed links (`world`, `base`, `base_link`) are OK but every moving link errors → nothing is publishing `/joint_states`, so the controllers aren't running. Usually Gazebo is **paused**: click ▶ bottom-left in the Gazebo window.

## `ros2: error: argument Call ... invalid choice: 'control'`
The `ros2 control` CLI isn't installed:
```bash
sudo apt install -y ros-lyrical-ros2controlcli
```

## `undefined symbol: has_buffer_fields_service_msgs__msg__ServiceEventInfo`
Mixed package versions: one ROS package came from a newer sync than the rest (apt said "Not Upgrading: 343"). Bring everything to the same release:
```bash
sudo apt update && sudo apt full-upgrade -y
```
Rebuild any source workspaces afterwards (`rm -rf build install log && colcon build`).

## Gazebo `Aborted (core dumped)` + RViz `Unable to create a suitable GLXContext`
Happened right after a `full-upgrade` that updated graphics libraries. **Reboot.** If RViz still can't get OpenGL:
```bash
export LIBGL_ALWAYS_SOFTWARE=1
```

## `Failed loading controller scaled_joint_trajectory_controller`
That's the real-robot controller and it doesn't load in sim. Launch with the plain one (`launch_sim.sh` already does):
```bash
ros2 launch ur_simulation_gz ur_sim_control.launch.py ur_type:=ur3 initial_joint_controller:=joint_trajectory_controller
```

## `Failed loading controller forward_velocity_controller`
The sim's config doesn't provide a usable velocity controller on Lyrical, and `velocity_controllers/JointGroupVelocityController` isn't installed. Check what is:
```bash
ros2 control list_controller_types
```
`forward_command_controller/ForwardCommandController` is available and does the same job with `interface_name: velocity`. That's `config/fwd_vel.yaml`:
```bash
ros2 run controller_manager spawner forward_velocity_controller -p config/fwd_vel.yaml
```
Note: Lyrical's spawner has no `-t` flag; the type goes in the YAML.

## Spawner: `Could not contact service /controller_manager/list_controllers` (repeating)
The sim isn't running (crashed or never launched). The controller manager lives inside Gazebo. Check `ros2 node list | grep controller_manager`, relaunch, click ▶, then spawn.

## Spawner says only `Failed loading controller ...`
The actual reason is printed in the **launch terminal** (`[controller_manager]` lines), not by the spawner.

## `colcon build`: `'distutils.core.setup()' was never called`
`setup.py` got mangled (a `sed` edit landed wrong / ran twice). Replace it with a clean one; the one in `src/bci_pipeline/setup.py` is known-good. Then:
```bash
rm -rf build install log && colcon build --symlink-install
```

## `ros2 run`: `No executable found`
The node isn't in `entry_points` in `setup.py`, or you didn't rebuild/re-source. Check:
```bash
ros2 pkg executables bci_pipeline
```

## Pasting Python into the terminal → `command not found`
Code blocks meant for a file (like `setup.py`) must go in the file (`nano setup.py`), not the shell.

## Arm keeps spinning after Ctrl+C
`ForwardCommandController` holds the last command. `./scripts/stop_arm.sh` sends zeros (`run_pipeline.sh` does this automatically on Ctrl+C).

## `Waiting for at least 1 matching subscription(s)...`
Nothing subscribes to that topic → that controller isn't loaded/active. Check `ros2 control list_controllers`.
