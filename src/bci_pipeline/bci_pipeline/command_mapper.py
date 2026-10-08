import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, Float64MultiArray


class CommandMapper(Node):
    def __init__(self):
        super().__init__('command_mapper')
        self.declare_parameter('speed', 0.3)       # rad/s for the base joint
        self.declare_parameter('rate_hz', 50.0)    # command publishing rate
        self.declare_parameter('max_accel', 0.0)   # rad/s^2; 0 = no smoothing
        self.declare_parameter('timeout_s', 1.0)   # stop if decoder goes quiet

        self.dt = 1.0 / self.get_parameter('rate_hz').value
        self.target = 0.0
        self.current = 0.0
        self.last_msg_time = self.get_clock().now()

        self.create_subscription(Float32MultiArray, '/bci/probs', self.on_probs, 10)
        self.pub = self.create_publisher(
            Float64MultiArray, '/forward_velocity_controller/commands', 10)
        self.create_timer(self.dt, self.tick)

    def on_probs(self, msg):
        speed = self.get_parameter('speed').value
        i = max(range(len(msg.data)), key=lambda k: msg.data[k])
        # 0 = left, 1 = right, 2 = rest
        self.target = {0: speed, 1: -speed}.get(i, 0.0)
        self.last_msg_time = self.get_clock().now()

    def tick(self):
        age = (self.get_clock().now() - self.last_msg_time).nanoseconds * 1e-9
        if age > self.get_parameter('timeout_s').value:
            self.target = 0.0

        a = self.get_parameter('max_accel').value
        if a > 0.0:
            step = a * self.dt
            self.current += max(-step, min(step, self.target - self.current))
        else:
            self.current = self.target

        # Only the base (shoulder_pan_joint) moves; other 5 joints held at 0 velocity.
        self.pub.publish(Float64MultiArray(data=[self.current, 0.0, 0.0, 0.0, 0.0, 0.0]))


def main():
    rclpy.init()
    node = CommandMapper()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
