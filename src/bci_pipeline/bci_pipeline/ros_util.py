"""Small helpers shared by the jitter nodes (ROS-side only)."""
import json
import time
from pathlib import Path


def load_trained(path):
    """Whole trained-params JSON. Refuses files trained on synthetic jitter."""
    from bci_pipeline.jitter_core import require_real_data_params
    params = json.loads(Path(path).expanduser().read_text())
    require_real_data_params(params, path)
    return params


def load_section(path, section):
    """Return one section of a trained-params JSON ({} if no file given).
    Refuses files trained on synthetic injected jitter (pre-v3)."""
    if not path:
        return {}
    return load_trained(path).get(section, {})


class RateMonitor:
    """Warns when messages arrive at a rate the filters were not designed for.

    The reducer's and mitigator's low-pass are defined relative to the
    command-stream Nyquist (cmd_hz / 2). If the real rate drifts, those
    frequencies drift with it, so say so instead of failing silently.
    """

    def __init__(self, node, expected_hz, what, tol=0.15, every_s=5.0):
        self.node, self.expected, self.what = node, float(expected_hz), what
        self.tol, self.every = tol, every_s
        self.t0, self.n = None, 0

    def tick(self):
        now = time.monotonic()
        if self.t0 is None:
            self.t0, self.n = now, 0
            return
        self.n += 1
        if now - self.t0 >= self.every:
            hz = self.n / (now - self.t0)
            if abs(hz - self.expected) > self.tol * self.expected:
                self.node.get_logger().warning(
                    f'{self.what} arriving at {hz:.1f} Hz but designed for {self.expected:g} Hz '
                    f'(Nyquist {self.expected / 2:g} Hz) - filter frequencies are off by '
                    f'{hz / self.expected:.2f}x. Pass the real rate as cmd_hz.')
            self.t0, self.n = now, 0


CONTROLLER_TOPIC = '/forward_velocity_controller/commands'


class SoftLimitGuard:
    """Enforces the joint soft limits on whatever a node sends to the controller.

    command_mapper limits its own command, but every stage after it (the
    Butterworth reducer's filter state, the learned mitigator) could
    still drive the arm past the limits. So the node that publishes to the
    controller applies the same rule (jitter_core.apply_soft_limits) using
    /joint_states. Only active when out_topic is the controller topic.
    """

    def __init__(self, node, out_topic, enabled=True):
        from rcl_interfaces.msg import ParameterDescriptor
        from rclpy.qos import qos_profile_sensor_data
        from sensor_msgs.msg import JointState
        from bci_pipeline.jitter_core import JOINTS, LIFT, PAN, SOFT_LIMITS, SoftLimiter
        num = ParameterDescriptor(dynamic_typing=True)
        node.declare_parameter('enforce_limits', bool(enabled))
        node.declare_parameter('pan_limits', list(SOFT_LIMITS[PAN]), num)
        node.declare_parameter('lift_limits', list(SOFT_LIMITS[LIFT]), num)
        g = lambda k: node.get_parameter(k).value
        self.node, self.joints = node, JOINTS
        self.active = bool(g('enforce_limits')) and out_topic == CONTROLLER_TOPIC
        self.limits = {PAN: tuple(float(x) for x in g('pan_limits')),
                       LIFT: tuple(float(x) for x in g('lift_limits'))}
        self.limiter = SoftLimiter(self.limits)
        self.pos = None
        self.n_held = 0
        if self.active:
            node.create_subscription(JointState, '/joint_states', self._on_js, qos_profile_sensor_data)

    def _on_js(self, msg):
        d = dict(zip(msg.name, msg.position))
        if all(j in d for j in self.joints):
            self.pos = [d[j] for j in self.joints]
            self.limiter.update(self.pos)

    def apply(self, v):
        if not self.active:
            return v
        out = self.limiter.apply(v)
        if (out != v).any():
            self.n_held += 1
            if self.n_held % 250 == 1:
                self.node.get_logger().warning(
                    f'soft limit: holding a joint at {self.pos[0]:.2f} / {self.pos[1]:.2f} rad '
                    f'(pan / lift), {self.n_held} commands limited so far')
        return out

    def describe(self):
        return (f'soft limits ON pan {self.limits[0]} lift {self.limits[1]}' if self.active
                else 'soft limits off (not publishing to the controller)')


def spin_quietly(node):
    """rclpy.spin that exits cleanly on Ctrl+C / SIGTERM (ROS Lyrical raises
    ExternalShutdownException instead of KeyboardInterrupt)."""
    import rclpy
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    except Exception as e:
        if type(e).__name__ != 'ExternalShutdownException':
            raise
    finally:
        try:
            node.destroy_node()
            if rclpy.ok():
                rclpy.shutdown()
        except Exception:
            pass
