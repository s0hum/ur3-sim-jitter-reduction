"""Turns decoder probabilities into UR3 joint velocities at a steady rate.

Accepts either probability layout on /bci/probs (rest is always last):
  3 classes  [left, right, rest]                  (3-class decoder)
  5 classes  [left, right, fists, feet, rest]     (eeg_decoder, PhysioNet)

Class -> motion (joint index in the 6-joint command, direction):
  left   -> shoulder_pan  (base)  +   rotate left
  right  -> shoulder_pan  (base)  -   rotate right
  fists  -> shoulder_lift         -   arm up
  feet   -> shoulder_lift         +   arm down
  rest   -> all zero

Soft limits: positions come from /joint_states; a joint already at a limit
is not driven further past it (the opposite direction is still allowed).

mirror_topic (default ''): also publish every command there. Used for the
"raw" condition, where the mapper drives the controller directly and the
logger still needs the command on /bci/cmd_clean.
"""
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Float32MultiArray, Float64MultiArray

# class index -> (joint index, direction); shared with the offline trainer
from bci_pipeline.jitter_core import CMD_HZ, JOINTS, LIFT, MAP_3, MAP_5, PAN, SoftLimiter  # noqa: E402
from bci_pipeline.ros_util import spin_quietly  # noqa: E402

NUMBER = ParameterDescriptor(dynamic_typing=True)


class CommandMapper(Node):
    def __init__(self):
        super().__init__('command_mapper')
        # NUMBER: accept `-p max_accel:=0` as well as `0.0` (ints are cast on read)
        self.declare_parameter('speed', 0.3, NUMBER)       # rad/s for the moving joint
        self.declare_parameter('rate_hz', CMD_HZ, NUMBER)   # command publishing rate (50 Hz)
        self.declare_parameter('max_accel', 0.0, NUMBER)   # rad/s^2; 0 = no smoothing
        self.declare_parameter('timeout_s', 1.0, NUMBER)   # stop if decoder goes quiet
        # soft position limits (rad). Lift: UR sim starts upright at -1.57.
        self.declare_parameter('pan_limits', [-3.0, 3.0], NUMBER)
        self.declare_parameter('lift_limits', [-2.4, -0.8], NUMBER)
        self.declare_parameter('mirror_topic', '')

        self.dt = 1.0 / float(self.get_parameter('rate_hz').value)
        self.target = [0.0] * 6
        self.current = [0.0] * 6
        self.pos = {}                              # joint name -> position
        self.last_msg_time = self.get_clock().now()
        self.warned_limit = set()
        self.limiter = None                        # SoftLimiter (hysteresis), built on first /joint_states

        self.create_subscription(Float32MultiArray, '/bci/probs', self.on_probs, 10)
        self.create_subscription(JointState, '/joint_states', self.on_joints, 10)
        self.pub = self.create_publisher(
            Float64MultiArray, '/forward_velocity_controller/commands', 10)
        mirror = str(self.get_parameter('mirror_topic').value)
        self.mirror = self.create_publisher(Float64MultiArray, mirror, 10) if mirror else None
        self.create_timer(self.dt, self.tick)

    def on_joints(self, msg):
        self.pos.update(zip(msg.name, msg.position))
        if all(j in self.pos for j in JOINTS):
            lims = {PAN: tuple(float(x) for x in self.get_parameter('pan_limits').value),
                    LIFT: tuple(float(x) for x in self.get_parameter('lift_limits').value)}
            if self.limiter is None or self.limiter.limits != lims:
                self.limiter = SoftLimiter(lims)
            self.limiter.update([self.pos[j] for j in JOINTS])

    def on_probs(self, msg):
        p = list(msg.data)
        mapping = MAP_5 if len(p) == 5 else MAP_3
        i = max(range(len(p)), key=lambda k: p[k])
        target = [0.0] * 6
        if i in mapping:
            joint, sign = mapping[i]
            target[joint] = sign * float(self.get_parameter('speed').value)
        self.target = target
        self.last_msg_time = self.get_clock().now()

    def limited(self, joint, v):
        """Zero velocity that would push a joint further past its soft limit.
        Latched with hysteresis (jitter_core.SoftLimiter) so a joint parked on
        the limit doesn't make the command chatter on/off."""
        if self.limiter is None or v == 0.0:
            return v
        name = JOINTS[joint]
        if self.limiter.blocks(joint, v):
            if name not in self.warned_limit:
                self.get_logger().warning(f'{name} at soft limit ({self.pos[name]:.2f} rad) - holding')
                self.warned_limit.add(name)
            return 0.0
        self.warned_limit.discard(name)
        return v

    def tick(self):
        age = (self.get_clock().now() - self.last_msg_time).nanoseconds * 1e-9
        if age > float(self.get_parameter('timeout_s').value):
            self.target = [0.0] * 6

        a = float(self.get_parameter('max_accel').value)
        for j in range(6):
            tgt = self.limited(j, self.target[j]) if j in (PAN, LIFT) else 0.0
            if a > 0.0:
                step = a * self.dt
                self.current[j] += max(-step, min(step, tgt - self.current[j]))
            else:
                self.current[j] = tgt
            self.current[j] = self.limited(j, self.current[j]) if j in (PAN, LIFT) else 0.0

        msg = Float64MultiArray(data=list(self.current))
        self.pub.publish(msg)
        if self.mirror is not None:
            self.mirror.publish(msg)


def main():
    rclpy.init()
    node = CommandMapper()
    spin_quietly(node)


if __name__ == '__main__':
    main()
