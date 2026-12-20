#!/usr/bin/env bash
# Second terminal while run_raw.sh / run_reduced.sh / run_learned.sh is going:
# prints, once a second, the PhysioNet cue (/bci/true_label), what the real
# decoder says (/bci/probs argmax), the command sent to the UR3 and the arm's
# measured pan / lift velocity, plus the running decision accuracy.
# Confirms the arm is being moved by the EEGMMIDB replay.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
python3 - <<'PY'
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import Float32MultiArray, Float64MultiArray, Int32

NAMES = ['left', 'right', 'fists', 'feet', 'rest']


class Watch(Node):
    def __init__(self):
        super().__init__('watch_decoder')
        self.cue = self.pred = None
        self.cmd = [0.0] * 6
        self.vel = {}
        self.n = self.hit = 0
        self.create_subscription(Int32, '/bci/true_label', lambda m: setattr(self, 'cue', m.data), 10)
        self.create_subscription(Float32MultiArray, '/bci/probs', self.on_probs, 10)
        self.create_subscription(Float64MultiArray, '/forward_velocity_controller/commands',
                                 lambda m: setattr(self, 'cmd', list(m.data)), 10)
        self.create_subscription(JointState, '/joint_states', self.on_js, qos_profile_sensor_data)
        self.create_timer(1.0, self.show)
        print('cue      decoder  conf   cmd pan/lift (rad/s)   arm pan/lift (rad/s)   acc')

    def on_probs(self, m):
        p = list(m.data)
        self.pred = max(range(len(p)), key=lambda k: p[k])
        self.conf = p[self.pred]
        if self.cue is not None:
            self.n += 1
            self.hit += int(self.pred == self.cue)

    def on_js(self, m):
        self.vel = dict(zip(m.name, m.velocity))

    def show(self):
        if self.pred is None:
            print('waiting for /bci/probs ... (is eeg_decoder running?)')
            return
        c = NAMES[self.cue] if self.cue is not None else '?'
        print(f'{c:<8} {NAMES[self.pred]:<8} {self.conf:4.2f}   {self.cmd[0]:+6.2f} / {self.cmd[1]:+6.2f}'
              f'          {self.vel.get("shoulder_pan_joint", 0):+6.2f} / '
              f'{self.vel.get("shoulder_lift_joint", 0):+6.2f}          '
              f'{self.hit / max(1, self.n):.2f}')


rclpy.init()
try:
    rclpy.spin(Watch())
except (KeyboardInterrupt, Exception):
    pass
PY
