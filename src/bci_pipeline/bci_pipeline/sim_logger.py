"""Records one session of the simulated arm to runs/sim/<session_id>/.

Subscribes to every stage of the pipeline plus the arm's /joint_states and
stores each message with its arrival time (and the joint_states header stamp),
so training and evaluation can replay exactly what each node saw.

Stops by itself once the decoder has gone quiet for stop_after_idle_s (the
replayed run is over), or on Ctrl+C / SIGTERM; either way it writes
streams.npz + manifest.json and appends a line to runs/index.csv.

  ros2 run bci_pipeline sim_logger --ros-args -p out_dir:=runs/sim/test \
      -p manifest_file:=/tmp/manifest.json
"""
import json
import signal as sig
import time

import numpy as np
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import Float32MultiArray, Float64MultiArray, Int32

from bci_pipeline.jitter_core import JOINTS
from bci_pipeline.simlog import TOPICS, save_session

NUMBER = ParameterDescriptor(dynamic_typing=True)


class SimLogger(Node):
    def __init__(self):
        super().__init__('sim_logger')
        self.declare_parameter('out_dir', '')
        self.declare_parameter('manifest_json', '{}')
        self.declare_parameter('manifest_file', '')     # JSON file (safer than a -p string)
        self.declare_parameter('stop_after_idle_s', 3.0, NUMBER)
        self.declare_parameter('max_duration_s', 900.0, NUMBER)
        g = lambda k: self.get_parameter(k).value
        self.out_dir = g('out_dir')
        if not self.out_dir:
            raise RuntimeError('out_dir is required')
        self.manifest = json.loads(g('manifest_json') or '{}')
        if g('manifest_file'):
            with open(g('manifest_file')) as f:
                self.manifest.update(json.load(f))
        self.idle = float(g('stop_after_idle_s'))
        self.max_dur = float(g('max_duration_s'))

        self.t0 = time.monotonic()
        self.data = {k: ([], []) for k in TOPICS}
        self.js = ([], [], [], [])          # t, stamp, pos, vel
        self.js_warned = False
        self.saved = False
        self.last_probs = None

        self.create_subscription(Float32MultiArray, TOPICS['probs'], self._mk('probs'), 50)
        self.create_subscription(Int32, TOPICS['true_label'], self._mk('true_label', scalar=True), 50)
        for k in ('cmd_clean', 'cmd_ctrl'):
            self.create_subscription(Float64MultiArray, TOPICS[k], self._mk(k), 100)
        self.create_subscription(JointState, '/joint_states', self.on_js, qos_profile_sensor_data)
        self.create_timer(0.5, self.check_done)
        self.get_logger().info(f'logging -> {self.out_dir}  ({json.dumps(self.manifest)})')

    def now(self):
        return time.monotonic() - self.t0

    def _mk(self, key, scalar=False):
        def cb(msg):
            t = self.now()
            self.data[key][0].append(t)
            self.data[key][1].append(int(msg.data) if scalar else list(msg.data))
            if key == 'probs':
                self.last_probs = t
        return cb

    def on_js(self, msg):
        idx = {n: i for i, n in enumerate(msg.name)}
        if not all(j in idx for j in JOINTS):
            if not self.js_warned:
                self.get_logger().warning(f'/joint_states missing joints: {msg.name}')
                self.js_warned = True
            return
        pos = [msg.position[idx[j]] for j in JOINTS]
        vel = [msg.velocity[idx[j]] for j in JOINTS] if len(msg.velocity) == len(msg.name) \
            else [np.nan] * 6
        st = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        for lst, v in zip(self.js, (self.now(), st, pos, vel)):
            lst.append(v)

    def check_done(self):
        t = self.now()
        if self.last_probs is not None and t - self.last_probs > self.idle:
            self.get_logger().info(f'decoder quiet for {self.idle:g} s - run finished')
            self.save()
            raise SystemExit
        if t > self.max_dur:
            self.get_logger().warning(f'max_duration_s {self.max_dur:g} reached')
            self.save()
            raise SystemExit

    def save(self):
        if self.saved:
            return
        self.saved = True
        streams = {}
        for k, (t, x) in self.data.items():
            streams[k + '_t'] = np.asarray(t, float)
            width = 5 if k == 'probs' else 6
            streams[k] = np.asarray(x, int) if k == 'true_label' else \
                (np.asarray(x, float) if x else np.zeros((0, width)))
        t, st, pos, vel = self.js
        streams.update(js_t=np.asarray(t, float), js_stamp=np.asarray(st, float),
                       js_pos=np.asarray(pos, float).reshape(-1, 6),
                       js_vel=np.asarray(vel, float).reshape(-1, 6))
        if len(vel) and np.isnan(streams['js_vel']).all() and len(t) > 2:
            # no velocity field: differentiate position against the sim stamp
            streams['js_vel'] = np.gradient(streams['js_pos'], streams['js_stamp'], axis=0)
            self.manifest['js_vel_source'] = 'd(position)/d(stamp)'
        self.manifest.setdefault('source', 'gazebo')
        out = save_session(self.out_dir, streams, self.manifest)
        n = {k: len(v[0]) for k, v in self.data.items()}
        self.get_logger().info(f'saved {out}  messages {n}  joint_states {len(t)}')


def main():
    rclpy.init()
    node = SimLogger()

    def stop(*_):
        node.save()
        raise SystemExit
    sig.signal(sig.SIGTERM, stop)
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    except Exception as e:            # ExternalShutdownException on Ctrl+C in newer rclpy
        if type(e).__name__ != 'ExternalShutdownException':
            node.get_logger().error(f'{type(e).__name__}: {e}')
    finally:
        node.save()
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
