"""Injects BCI-realistic jitter into the joint-velocity command stream.

Sits between command_mapper and the controller (or the jitter_reducer):

  command_mapper --/bci/cmd_clean--> jitter_injector --out_topic--> controller | jitter_reducer

Jitter (research plan, Phase 3), all on the driven joints (pan, lift):
  sigma             additive Gaussian noise, rad/s
  tremor_amp/_hz    4-6 Hz Parkinsonian tremor, rad/s at tremor_hz
  spurious_per_min  false activations: a random wrong command for spurious_s
  drop_prob         dropped command -> controller holds the last one

The tremor is injected HERE, at the command rate (50 Hz, Nyquist 25 Hz),
because the 4 Hz decision stream (Nyquist 2 Hz) cannot carry a 4-6 Hz
signal without aliasing. The node refuses to start if tremor_hz >= cmd_hz / 2.

Same seed -> same noise sequence, so a jittered run and a reduced run see
identical injected jitter.

  ros2 run bci_pipeline jitter_injector --ros-args -p params_file:=models/jitter_reducer_S001.json
"""
import numpy as np
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

from bci_pipeline.jitter_core import CMD_HZ, INJECTION_DEFAULTS, JitterInjector, nyquist
from bci_pipeline.ros_util import RateMonitor, SoftLimitGuard, load_section, spin_quietly

NUMBER = ParameterDescriptor(dynamic_typing=True)


class JitterInjectorNode(Node):
    def __init__(self):
        super().__init__('jitter_injector')
        self.declare_parameter('params_file', '')       # trained JSON: uses its 'injection' block
        base = dict(INJECTION_DEFAULTS)
        trained = load_section(self.get_parameter('params_file').value, 'injection')
        base.update({k: v for k, v in trained.items() if k in base})
        # -p overrides beat the JSON (JSON values are only the defaults)
        for k, v in base.items():
            if k == 'seed':
                self.declare_parameter(k, int(v))
            else:
                self.declare_parameter(k, float(v), NUMBER)
        self.declare_parameter('cmd_hz', CMD_HZ, NUMBER)
        self.declare_parameter('enable', True)
        self.declare_parameter('in_topic', '/bci/cmd_clean')
        self.declare_parameter('out_topic', '/forward_velocity_controller/commands')

        g = lambda k: self.get_parameter(k).value
        p = {k: (int(g(k)) if k == 'seed' else float(g(k))) for k in base}
        self.cmd_hz = float(g('cmd_hz'))
        self.inj = JitterInjector(cmd_hz=self.cmd_hz, **p)     # raises if it would alias
        self.enable = bool(g('enable'))
        self.rate = RateMonitor(self, self.cmd_hz, 'commands into jitter_injector')
        self.guard = SoftLimitGuard(self, g('out_topic'))   # only if driving the controller

        self.pub = self.create_publisher(Float64MultiArray, g('out_topic'), 10)
        self.create_subscription(Float64MultiArray, g('in_topic'), self.on_cmd, 10)
        self.get_logger().info(
            f'{"INJECTING" if self.enable else "pass-through (enable=false)"} '
            f'{g("in_topic")} -> {g("out_topic")} | command stream {self.cmd_hz:g} Hz, '
            f'Nyquist {nyquist(self.cmd_hz):g} Hz | sigma {p["sigma"]:g} rad/s, tremor '
            f'{p["tremor_amp"]:g} rad/s @ {p["tremor_hz"]:g} Hz, spurious '
            f'{p["spurious_per_min"]:g}/min x {p["spurious_s"]:g} s, drop {p["drop_prob"]:g}, '
            f'seed {p["seed"]} | {self.guard.describe()}')

    def on_cmd(self, msg):
        self.rate.tick()
        v = np.asarray(msg.data, dtype=float)
        if len(v) != 6:
            self.get_logger().error(f'expected 6 joint velocities, got {len(v)}',
                                    throttle_duration_sec=5.0)
            return
        out = self.guard.apply(self.inj.step(v) if self.enable else v)
        self.pub.publish(Float64MultiArray(data=[float(x) for x in out]))


def main():
    rclpy.init()
    node = JitterInjectorNode()
    spin_quietly(node)


if __name__ == '__main__':
    main()
