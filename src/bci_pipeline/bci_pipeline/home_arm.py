"""Drive the UR3 back to a fixed start pose with velocity commands, then exit.

Run before every logged session so all conditions (raw / reduced /
learned) start from the same pose and hit the soft limits at the same places.

  ros2 run bci_pipeline home_arm                     # pan 0, lift -1.57
  ros2 run bci_pipeline home_arm --ros-args -p pan:=0.5
"""
import time

import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray

from bci_pipeline.jitter_core import JOINTS, LIFT, PAN

NUMBER = ParameterDescriptor(dynamic_typing=True)


class HomeArm(Node):
    def __init__(self):
        super().__init__('home_arm')
        self.declare_parameter('pan', 0.0, NUMBER)
        self.declare_parameter('lift', -1.57, NUMBER)
        self.declare_parameter('gain', 1.5, NUMBER)        # 1/s
        self.declare_parameter('max_vel', 0.5, NUMBER)     # rad/s
        self.declare_parameter('tol', 0.01, NUMBER)        # rad
        self.declare_parameter('timeout_s', 30.0, NUMBER)
        g = lambda k: float(self.get_parameter(k).value)
        self.goal = {PAN: g('pan'), LIFT: g('lift')}
        self.k, self.vmax, self.tol, self.timeout = g('gain'), g('max_vel'), g('tol'), g('timeout_s')
        self.pos = None
        self.t0 = time.monotonic()
        self.settled = 0
        self.pub = self.create_publisher(Float64MultiArray, '/forward_velocity_controller/commands', 10)
        self.create_subscription(JointState, '/joint_states', self.on_js, qos_profile_sensor_data)
        self.create_timer(0.02, self.tick)

    def on_js(self, msg):
        d = dict(zip(msg.name, msg.position))
        if all(j in d for j in JOINTS):
            self.pos = [d[j] for j in JOINTS]

    def tick(self):
        if time.monotonic() - self.t0 > self.timeout:
            self.get_logger().warning('timeout before reaching home pose')
            self.finish()
        if self.pos is None:
            return
        cmd = [0.0] * 6
        err_max = 0.0
        for j, q in self.goal.items():
            e = q - self.pos[j]
            err_max = max(err_max, abs(e))
            cmd[j] = max(-self.vmax, min(self.vmax, self.k * e))
        self.pub.publish(Float64MultiArray(data=cmd))
        self.settled = self.settled + 1 if err_max < self.tol else 0
        if self.settled >= 10:
            self.get_logger().info(f'home: pan {self.pos[PAN]:.3f}  lift {self.pos[LIFT]:.3f}')
            self.finish()

    def finish(self):
        self.pub.publish(Float64MultiArray(data=[0.0] * 6))
        raise SystemExit


def main():
    rclpy.init()
    node = HomeArm()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
