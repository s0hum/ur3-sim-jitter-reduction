"""LEARNED jitter mitigator: the decoder trained on simulated-arm logs.

Drop-in alternative to jitter_reducer (same place in the chain):

  eeg_decoder --/bci/probs-----------------------------------+
                                                             v
  command_mapper --/bci/cmd_clean--> jitter_mitigator --> controller

On every mapper command it updates the causal features (decoder probability
history + command history; all real decoder output, nothing injected),
predicts the intended class with the trained model and publishes the
low-passed joint velocities. Logic lives in
mitigator_core so train_mitigator runs the same code offline.

  ros2 run bci_pipeline jitter_mitigator --ros-args \
      -p params_file:=models/jitter_mitigator_S001.json
"""
from pathlib import Path

import numpy as np
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, Float64MultiArray, Int32

from bci_pipeline.mitigator_core import Mitigator
from bci_pipeline.ros_util import RateMonitor, SoftLimitGuard, load_trained, spin_quietly

NUMBER = ParameterDescriptor(dynamic_typing=True)


class JitterMitigatorNode(Node):
    def __init__(self):
        super().__init__('jitter_mitigator')
        self.declare_parameter('params_file', '')
        self.declare_parameter('cmd_hz', 0.0, NUMBER)        # 0 -> rate stored in the JSON
        self.declare_parameter('decision_hz', 0.0, NUMBER)
        self.declare_parameter('in_topic', '/bci/cmd_clean')
        self.declare_parameter('probs_topic', '/bci/probs')
        self.declare_parameter('out_topic', '/forward_velocity_controller/commands')
        g = lambda k: self.get_parameter(k).value
        path = g('params_file')
        if not path:
            raise RuntimeError('params_file is required (train it: ./scripts/train_mitigator.sh)')
        load_trained(path)          # refuses mitigators trained on synthetic jitter
        self.mit = Mitigator.load(path, cmd_hz=float(g('cmd_hz')) or None,
                                  decision_hz=float(g('decision_hz')) or None)
        self.new_probs = None
        self.rate = RateMonitor(self, self.mit.cmd_hz, 'commands into jitter_mitigator')
        self.guard = SoftLimitGuard(self, g('out_topic'))
        self.pub = self.create_publisher(Float64MultiArray, g('out_topic'), 10)
        self.pub_cls = self.create_publisher(Int32, '/bci/mitigator_class', 10)
        self.create_subscription(Float32MultiArray, g('probs_topic'), self.on_probs, 10)
        self.create_subscription(Float64MultiArray, g('in_topic'), self.on_cmd, 10)
        f = self.mit.features.p
        self.get_logger().info(
            f'{g("in_topic")} + {g("probs_topic")} -> {g("out_topic")} | {Path(path).name}: '
            f'{len(self.mit.features.names())} features (probs {f["use_probs"]}, cmd '
            f'{f["use_cmd"]}), {self.mit.output.describe()} | {self.guard.describe()}')

    def on_probs(self, msg):
        self.new_probs = np.asarray(msg.data, dtype=float)

    def on_cmd(self, msg):
        self.rate.tick()
        v = np.asarray(msg.data, dtype=float)
        if len(v) != 6:
            self.get_logger().error(f'expected 6 joint velocities, got {len(v)}',
                                    throttle_duration_sec=5.0)
            return
        out, p = self.mit.step(v, self.new_probs)
        out = self.guard.apply(out)      # the filter state is NOT changed by the limit
        self.new_probs = None
        self.pub.publish(Float64MultiArray(data=[float(x) for x in out]))
        self.pub_cls.publish(Int32(data=int(np.argmax(p))))


def main():
    rclpy.init()
    node = JitterMitigatorNode()
    spin_quietly(node)


if __name__ == '__main__':
    main()
