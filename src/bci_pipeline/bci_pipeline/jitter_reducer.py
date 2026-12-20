"""Command-level jitter reducer, trained offline by train_reducer.

  command_mapper --/bci/cmd_clean--> jitter_reducer --> /forward_velocity_controller/commands

The input is the real decoder's command stream (PhysioNet EEG -> CSP+LDA ->
mapper). Params files trained on synthetic injected jitter are refused.

  1. direction gate: a new (joint, direction) must persist gate_s before it
     passes; until then the last accepted command is held.
  2. causal Butterworth low-pass. The cutoff is stored as cutoff_frac x the
     DECISION Nyquist (decision_hz / 2): the decoder changes its mind at most
     decision_hz times a second, so real intent has no content above that.
     The filter is designed against the COMMAND Nyquist (cmd_hz / 2):
        Wn = cutoff_frac * (decision_hz / 2) / (cmd_hz / 2)
     so the trained setting stays correct if either rate is changed.

  ros2 run bci_pipeline jitter_reducer --ros-args -p params_file:=models/jitter_reducer_S001.json
"""
import json
from pathlib import Path

import numpy as np
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

from bci_pipeline.jitter_core import CMD_HZ, DECISION_HZ, REDUCER_DEFAULTS, JitterReducer
from bci_pipeline.ros_util import RateMonitor, SoftLimitGuard, load_section, spin_quietly

NUMBER = ParameterDescriptor(dynamic_typing=True)


class JitterReducerNode(Node):
    def __init__(self):
        super().__init__('jitter_reducer')
        self.declare_parameter('params_file', '')       # trained JSON: uses its 'reducer' block
        path = self.get_parameter('params_file').value
        base = dict(REDUCER_DEFAULTS)
        trained = load_section(path, 'reducer')
        base.update({k: v for k, v in trained.items() if k in base})
        rates = load_section(path, 'rates')
        for k, v in base.items():
            self.declare_parameter(k, float(v), NUMBER)
        self.declare_parameter('cmd_hz', float(rates.get('cmd_hz', CMD_HZ)), NUMBER)
        self.declare_parameter('decision_hz', float(rates.get('decision_hz', DECISION_HZ)), NUMBER)
        self.declare_parameter('in_topic', '/bci/cmd_clean')
        self.declare_parameter('out_topic', '/forward_velocity_controller/commands')

        g = lambda k: self.get_parameter(k).value
        p = {k: float(g(k)) for k in base}
        p['order'] = int(p['order'])
        self.cmd_hz, self.decision_hz = float(g('cmd_hz')), float(g('decision_hz'))
        self.red = JitterReducer(cmd_hz=self.cmd_hz, decision_hz=self.decision_hz, **p)
        self.rate = RateMonitor(self, self.cmd_hz, 'commands into jitter_reducer')
        self.guard = SoftLimitGuard(self, g('out_topic'))

        self.pub = self.create_publisher(Float64MultiArray, g('out_topic'), 10)
        self.create_subscription(Float64MultiArray, g('in_topic'), self.on_cmd, 10)
        src = f'trained params {Path(path).name}' if path else 'DEFAULT (untrained) params'
        self.get_logger().info(f'{g("in_topic")} -> {g("out_topic")} | {src}: {self.red.describe()} | {self.guard.describe()}')
        if rates and (abs(rates.get('cmd_hz', self.cmd_hz) - self.cmd_hz) > 1e-6
                      or abs(rates.get('decision_hz', self.decision_hz) - self.decision_hz) > 1e-6):
            self.get_logger().warning(
                f'running at decision {self.decision_hz:g} Hz / command {self.cmd_hz:g} Hz but '
                f'trained at {rates.get("decision_hz")} / {rates.get("cmd_hz")} Hz: the cutoff '
                f'has been rescaled to the new Nyquist ({json.dumps(p)})')

    def on_cmd(self, msg):
        self.rate.tick()
        v = np.asarray(msg.data, dtype=float)
        if len(v) != 6:
            self.get_logger().error(f'expected 6 joint velocities, got {len(v)}',
                                    throttle_duration_sec=5.0)
            return
        out = self.guard.apply(self.red.step(v))
        self.pub.publish(Float64MultiArray(data=[float(x) for x in out]))


def main():
    rclpy.init()
    node = JitterReducerNode()
    spin_quietly(node)


if __name__ == '__main__':
    main()
