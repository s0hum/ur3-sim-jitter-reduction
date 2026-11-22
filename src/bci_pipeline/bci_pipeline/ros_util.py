"""Small helpers shared by the jitter nodes (ROS-side only)."""
import json
import time
from pathlib import Path


def load_section(path, section):
    """Return one section of a trained-params JSON ({} if no file given)."""
    if not path:
        return {}
    return json.loads(Path(path).expanduser().read_text()).get(section, {})


class RateMonitor:
    """Warns when messages arrive at a rate the filters were not designed for.

    The injector's tremor and the reducer's low-pass are defined relative to
    the command-stream Nyquist (cmd_hz / 2). If the real rate drifts, those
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
