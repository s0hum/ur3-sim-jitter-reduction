import random

import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

NUMBER = ParameterDescriptor(dynamic_typing=True)

CLASSES = ['left', 'right', 'rest']
# Scripted "true" intent: (class index, seconds). Loops forever.
SCRIPT = [(2, 3.0), (0, 5.0), (2, 3.0), (1, 5.0)]


class FakeDecoder(Node):
    def __init__(self):
        super().__init__('fake_decoder')
        # NUMBER: accept `-p flicker:=0` as well as `0.0` (cast on read)
        self.declare_parameter('rate_hz', 4.0, NUMBER)   # how often a "decision" comes out
        self.declare_parameter('flicker', 0.2, NUMBER)   # chance each decision is wrong
        self.dt = 1.0 / float(self.get_parameter('rate_hz').value)
        self.t = 0.0
        self.pub = self.create_publisher(Float32MultiArray, '/bci/probs', 10)
        self.create_timer(self.dt, self.tick)
        self.get_logger().info(f'Publishing /bci/probs {CLASSES} at {1/self.dt:.1f} Hz')

    def true_class(self):
        t = self.t % sum(d for _, d in SCRIPT)
        for c, d in SCRIPT:
            if t < d:
                return c
            t -= d
        return 2

    def tick(self):
        c = self.true_class()
        if random.random() < float(self.get_parameter('flicker').value):
            c = random.choice([i for i in range(len(CLASSES)) if i != c])
        probs = [random.uniform(0.0, 0.2) for _ in CLASSES]
        probs[c] += 0.6
        total = sum(probs)
        self.pub.publish(Float32MultiArray(data=[p / total for p in probs]))
        self.t += self.dt


def main():
    rclpy.init()
    node = FakeDecoder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
