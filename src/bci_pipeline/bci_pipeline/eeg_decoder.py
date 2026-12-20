"""Replays REAL PhysioNet EEGMMIDB EEG through the trained CSP+LDA decoder.

Plays one or more PhysioNet EEGMMIDB runs back-to-back in real time,
filters them causally in small chunks (like a live amplifier stream), and
every 1/rate_hz seconds classifies the most recent window with the trained
CSP+LDA model.

Publishes
  /bci/probs       Float32MultiArray [p_left, p_right, p_fists, p_feet, p_rest]
  /bci/true_label  Int32  the cue the subject was actually given at that moment
                          (0 left, 1 right, 2 fists, 3 feet, 4 rest)

  ros2 run bci_pipeline eeg_decoder                         # replays the model's test runs
  ros2 run bci_pipeline eeg_decoder --ros-args -p runs:=11,13
"""
import json
from pathlib import Path

import joblib
import numpy as np
import rclpy
from rcl_interfaces.msg import ParameterDescriptor
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray, Int32

from bci_pipeline.eeg_common import (CLASSES, DEFAULT_DATA_DIR, DEFAULT_MODEL_DIR,
                                     REST, CausalFilter, label_timeline, load_run,
                                     make_sos, run_kind)
from bci_pipeline.fold_decoders import block_of, blocks_for
from bci_pipeline.jitter_core import DECISION_HZ

TICK_HZ = 40.0          # how often samples are pushed through the filter


class EEGDecoder(Node):
    def __init__(self):
        super().__init__('eeg_decoder')
        self.declare_parameter('subject', 1)
        self.declare_parameter('runs', '')             # '' -> the model's held-out test runs
        self.declare_parameter('data_dir', str(DEFAULT_DATA_DIR))
        self.declare_parameter('model_path', '')       # '' -> models/csp_lda_S###.joblib
        # dynamic_typing: accept `-p speed:=2` as well as `2.0` (cast on read)
        number = ParameterDescriptor(dynamic_typing=True)
        self.declare_parameter('rate_hz', DECISION_HZ, number)  # decisions per second (4)
        self.declare_parameter('speed', 1.0, number)    # 1.0 = real time
        self.declare_parameter('loop', True)
        # with loop:=false, exit the process once the playlist is done (used by
        # collect_sim_data.sh so each logged session is exactly one replay)
        self.declare_parameter('exit_when_done', False)
        # blocked out-of-fold decoders (fold_decoders): for runs listed in the
        # map, each block of the run is decoded by a model that never saw it
        self.declare_parameter('fold_map', '')

        g = lambda k: self.get_parameter(k).value
        subject = int(g('subject'))
        model_path = g('model_path') or str(
            DEFAULT_MODEL_DIR / f'csp_lda_S{subject:03d}.joblib')
        model = joblib.load(Path(model_path).expanduser())
        self.pipe, cfg = model['pipeline'], model['config']
        if list(cfg['classes']) != CLASSES:
            raise RuntimeError(f'model classes {cfg["classes"]} != {CLASSES}; retrain it')

        runs_str = str(g('runs')).strip()
        runs = ([int(r) for r in runs_str.replace(' ', ',').split(',') if r]
                if runs_str else list(cfg['test_runs']))
        self.fold_blocks = {}
        fm = str(g('fold_map')).strip()
        if fm:
            fmap = json.loads(Path(fm).expanduser().read_text())
            for r in runs:
                blocks = blocks_for(fmap, r)
                if blocks:
                    self.fold_blocks[r] = [(a, b, joblib.load(mp)['pipeline']) for a, b, mp in blocks]
            self.get_logger().info(f'fold map {Path(fm).name}: out-of-fold block decoders for runs '
                                   f'{sorted(self.fold_blocks)}')
        for r in runs:
            if subject == cfg['subject'] and r in cfg['train_runs'] and r not in self.fold_blocks:
                self.get_logger().warning(
                    f'R{r:02d} was used for TRAINING - accuracy will look inflated')

        # Load every run in the playlist up front: (run, data, labels)
        self.playlist = []
        for r in runs:
            raw = load_run(g('data_dir'), subject, r)
            self.sf = raw.info['sfreq']
            self.playlist.append((r, raw.get_data(picks=cfg['channels']),
                                  label_timeline(raw, r)))
        n_ch = self.playlist[0][1].shape[0]
        self.win = int(cfg['win_s'] * self.sf)
        self.filt = CausalFilter(make_sos(self.sf, cfg['band'], cfg['notch']), n_ch)
        self.buf = np.zeros((n_ch, self.win))

        self.speed = float(g('speed'))
        self.loop = bool(g('loop'))
        self.exit_when_done = bool(g('exit_when_done'))
        self.ticks_per_decision = max(1, round(TICK_HZ / float(g('rate_hz'))))
        self.idx = -1
        self.n_hits = self.n_dec = 0
        self.done = False
        self._next_run()

        self.pub = self.create_publisher(Float32MultiArray, '/bci/probs', 10)
        self.pub_true = self.create_publisher(Int32, '/bci/true_label', 10)
        self.create_timer(1.0 / TICK_HZ, self.tick)
        total = sum(x.shape[1] for _, x, _ in self.playlist) / self.sf
        self.get_logger().info(
            f'S{subject:03d} runs {runs} ({total:.0f} s), {n_ch} ch @ {self.sf:.0f} Hz, '
            f'window {cfg["win_s"]} s, {TICK_HZ / self.ticks_per_decision:.1f} '
            f'decisions/s, classes {CLASSES}, model {model_path}')

    def _next_run(self):
        """Advance to the next run in the playlist and reset the stream state.

        Each run is a separate recording, so the filter memory and the window
        buffer are cleared at every boundary (no splicing across recordings).
        """
        self.idx += 1
        if self.idx >= len(self.playlist):
            if not self.loop:
                self.done = True
                if self.exit_when_done:
                    self.get_logger().info(
                        f'playlist done - running accuracy {self.n_hits / max(1, self.n_dec):.2f} '
                        f'over {self.n_dec} decisions; exiting')
                    raise SystemExit
                return
            self.idx = 0
        self.run, self.x, self.y = self.playlist[self.idx]
        self.pos = 0.0
        self.filled = 0
        self.ticks = 0
        self.buf[:] = 0.0
        self.filt.reset()
        if hasattr(self, 'pub'):
            self.get_logger().info(f'now replaying R{self.run:02d} ({" ".join(run_kind(self.run))})')

    def tick(self):
        if self.done:
            return
        n_total = self.x.shape[1]
        if self.pos >= n_total:
            self._next_run()
            if self.done:
                return
            n_total = self.x.shape[1]

        a = int(self.pos)
        self.pos += self.sf * self.speed / TICK_HZ
        b = min(int(self.pos), n_total)
        if b > a:
            chunk = self.filt.process(self.x[:, a:b])
            k = chunk.shape[1]
            self.buf = np.roll(self.buf, -k, axis=1)
            self.buf[:, -k:] = chunk[:, -self.win:]
            self.filled += k

        self.ticks += 1
        if self.ticks % self.ticks_per_decision:
            return

        truth = int(self.y[max(0, b - 1)])
        if self.filled < self.win + int(self.sf):    # window + 1 s filter settle
            probs = np.eye(len(CLASSES))[REST]
        else:
            # predict_proba only has columns for classes seen in training;
            # place them into the full 5-slot vector (missing classes = 0)
            pipe = self.pipe
            if self.run in self.fold_blocks:
                blocks = self.fold_blocks[self.run]
                pipe = blocks[block_of(blocks, b)][2]
            p = pipe.predict_proba(self.buf[np.newaxis])[0]
            probs = np.zeros(len(CLASSES))
            probs[pipe.classes_] = p
            self.n_dec += 1
            self.n_hits += int(np.argmax(probs) == truth)
            if self.n_dec % 40 == 0:
                self.get_logger().info(
                    f'R{self.run:02d} t={b / self.sf:6.1f}s  truth={CLASSES[truth]:<5} '
                    f'pred={CLASSES[int(np.argmax(probs))]:<5}  running accuracy '
                    f'{self.n_hits / self.n_dec:.2f} over {self.n_dec} decisions')

        self.pub.publish(Float32MultiArray(data=[float(p) for p in probs]))
        self.pub_true.publish(Int32(data=truth))


def main():
    rclpy.init()
    node = EEGDecoder()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
