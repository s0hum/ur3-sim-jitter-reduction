from collections import Counter, deque

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

REST = 2  # index of the "rest" class: [left, right, rest]


def one_hot(i, n):
    return [1.0 if k == i else 0.0 for k in range(n)]


def argmax(v):
    return max(range(len(v)), key=lambda k: v[k])


class JitterFilter(Node):
    """Sits between the decoder (/bci/probs) and the mapper.

    mode:
      none  - pass probabilities through unchanged (baseline)
      ema   - exponential moving average of probabilities
      vote  - majority vote over the last vote_n decisions
      full  - EMA + confidence threshold + dwell (class must win dwell_k times in a row)
    """

    def __init__(self):
        super().__init__('jitter_filter')
        self.declare_parameter('mode', 'full')
        self.declare_parameter('alpha', 0.3)       # EMA weight on newest output
        self.declare_parameter('vote_n', 5)        # window for majority vote
        self.declare_parameter('threshold', 0.5)   # min smoothed confidence to act
        self.declare_parameter('dwell_k', 3)       # consecutive wins needed to switch

        self.ema = None
        self.history = deque(maxlen=self.get_parameter('vote_n').value)
        self.decided = REST
        self.candidate = REST
        self.count = 0

        self.create_subscription(Float32MultiArray, '/bci/probs', self.on_probs, 10)
        self.pub = self.create_publisher(Float32MultiArray, '/bci/probs_filtered', 10)
        self.get_logger().info(f"mode = {self.get_parameter('mode').value}")

    def on_probs(self, msg):
        p = list(msg.data)
        n = len(p)
        mode = self.get_parameter('mode').value

        a = self.get_parameter('alpha').value
        if self.ema is None:
            self.ema = p
        else:
            self.ema = [a * x + (1 - a) * y for x, y in zip(p, self.ema)]

        if mode == 'none':
            out = p
        elif mode == 'ema':
            out = self.ema
        elif mode == 'vote':
            self.history.append(argmax(p))
            out = one_hot(Counter(self.history).most_common(1)[0][0], n)
        else:  # full
            i = argmax(self.ema)
            if self.ema[i] < self.get_parameter('threshold').value:
                i = REST
            if i == self.candidate:
                self.count += 1
            else:
                self.candidate, self.count = i, 1
            if self.count >= self.get_parameter('dwell_k').value:
                self.decided = self.candidate
            out = one_hot(self.decided, n)

        self.pub.publish(Float32MultiArray(data=out))


def main():
    rclpy.init()
    node = JitterFilter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
