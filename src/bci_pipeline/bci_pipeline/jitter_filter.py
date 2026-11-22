"""Decision-level jitter filter: sits between the decoder (/bci/probs) and the mapper.

mode:
  none  - pass probabilities through unchanged (baseline)
  ema   - exponential moving average of probabilities
  vote  - majority vote over the last vote_n decisions
  full  - EMA + confidence threshold + dwell (class must win dwell_k times in a row)

params_file: trained JSON from train_reducer; its 'decision_filter' block sets
the defaults (any -p you pass still wins).

"rest" is always the LAST class: [left, right, rest] from fake_decoder,
[left, right, fists, feet, rest] from eeg_decoder. Works for both.
The logic lives in jitter_core.DecisionFilter so the offline trainer runs
exactly the same code.
"""
from pathlib import Path

import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

from bci_pipeline.jitter_core import DecisionFilter
from bci_pipeline.ros_util import load_section

NUMBER = ParameterDescriptor(dynamic_typing=True)


class JitterFilter(Node):
    def __init__(self):
        super().__init__('jitter_filter')
        self.declare_parameter('params_file', '')
        path = self.get_parameter('params_file').value
        base = dict(mode='full', alpha=0.3, vote_n=5, threshold=0.5, dwell_k=3)
        base.update({k: v for k, v in load_section(path, 'decision_filter').items() if k in base})
        self.declare_parameter('mode', str(base['mode']))
        # NUMBER: accept `-p threshold:=1` as well as `1.0` (cast on read)
        self.declare_parameter('alpha', float(base['alpha']), NUMBER)        # EMA weight on newest
        self.declare_parameter('vote_n', int(base['vote_n']))                # majority-vote window
        self.declare_parameter('threshold', float(base['threshold']), NUMBER)  # min confidence
        self.declare_parameter('dwell_k', int(base['dwell_k']))              # wins needed to switch

        g = lambda k: self.get_parameter(k).value
        self.filt = DecisionFilter(mode=g('mode'), alpha=float(g('alpha')), vote_n=int(g('vote_n')),
                                   threshold=float(g('threshold')), dwell_k=int(g('dwell_k')))
        self.create_subscription(Float32MultiArray, '/bci/probs', self.on_probs, 10)
        self.pub = self.create_publisher(Float32MultiArray, '/bci/probs_filtered', 10)
        src = f' (trained: {Path(path).name})' if path else ''
        self.get_logger().info(
            f'mode = {g("mode")}  alpha {float(g("alpha")):g}  threshold {float(g("threshold")):g}  '
            f'dwell_k {int(g("dwell_k"))}  vote_n {int(g("vote_n"))}{src}')

    def on_probs(self, msg):
        self.pub.publish(Float32MultiArray(data=[float(x) for x in self.filt.step(msg.data)]))


def main():
    rclpy.init()
    node = JitterFilter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
