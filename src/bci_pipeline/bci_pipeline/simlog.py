"""Session logs from the simulated arm: format, loading, alignment, run index.

One session = one PhysioNet run replayed through the pipeline under one
condition (raw / reduced / learned). Since v3 nothing synthetic is injected:
the jitter is the real decoder's output on real EEG. Written by the sim_logger node (Gazebo) or by
sim_twin (offline stand-in, for testing). Layout:

  runs/sim/<session_id>/
      manifest.json   who/what/when: subject, run, seed, condition, split,
                      decoder, params files, jitter_source, rates, git commit,
                      source (gazebo | twin), message counts, real-time factor
      streams.npz     every topic as arrival-time + data arrays:
                        probs_t, probs            (n, 5)   /bci/probs
                        true_label_t, true_label  (n,)     /bci/true_label
                        cmd_clean_t, cmd_clean    (n, 6)   /bci/cmd_clean
                        cmd_jittered_t, cmd_jittered (n, 6) /bci/cmd_jittered (pre-v3 only)
                        cmd_ctrl_t, cmd_ctrl      (n, 6)   /forward_velocity_controller/commands
                        js_t, js_stamp, js_pos, js_vel (n, 6) /joint_states (jitter_core.JOINTS order)
                      times are seconds since the logger started (wall clock),
                      js_stamp is the message header stamp (sim time).
  runs/index.csv      one line per session (appended), the run log.
"""
import csv
import json
import os
import socket
import subprocess
import time
from pathlib import Path

import numpy as np

from bci_pipeline.jitter_core import CMD_HZ

TOPICS = dict(
    probs='/bci/probs',
    true_label='/bci/true_label',
    cmd_clean='/bci/cmd_clean',
    cmd_ctrl='/forward_velocity_controller/commands',
)
DEFAULT_RUNS_DIR = Path.home() / 'ur3-sim-jitter-reduction' / 'runs'
# v2: soft limits enforced by the controller-facing node (v1 sessions let the
# arm leave its limits).
# v3: NO synthetic jitter. Sessions are real PhysioNet decoder output only;
# v1/v2 sessions had injected Gaussian / tremor / spurious / dropped-command
# jitter and are skipped by training and evaluation.
PIPELINE_VERSION = 3
INDEX_FIELDS = ['session_id', 'created', 'source', 'split', 'condition', 'subject', 'run',
                'seed', 'decoder_model', 'duration_s', 'n_cmd', 'n_js', 'rtf',
                'decision_acc', 'git_commit', 'notes']


def git_commit(repo_dir):
    try:
        out = subprocess.run(['git', '-C', str(repo_dir), 'rev-parse', '--short', 'HEAD'],
                             capture_output=True, text=True, timeout=5)
        dirty = subprocess.run(['git', '-C', str(repo_dir), 'status', '--porcelain'],
                               capture_output=True, text=True, timeout=5).stdout.strip()
        return out.stdout.strip() + ('+dirty' if dirty else '') if out.returncode == 0 else ''
    except Exception:
        return ''


def session_id(condition, run, seed, split):
    return f'{time.strftime("%Y%m%d-%H%M%S")}_{split}_{condition}_R{run:02d}_s{seed}'


def save_session(out_dir, streams, manifest, runs_dir=None):
    """Write streams.npz + manifest.json, append to runs/index.csv."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    arrays = {k: np.asarray(v) for k, v in streams.items()}
    np.savez_compressed(out_dir / 'streams.npz', **arrays)
    n_cmd = int(len(arrays.get('cmd_ctrl_t', [])))
    n_js = int(len(arrays.get('js_t', [])))
    t_cmd = arrays.get('cmd_ctrl_t', np.zeros(0))
    dur = float(t_cmd[-1] - t_cmd[0]) if len(t_cmd) > 1 else 0.0
    rtf = np.nan
    if n_js > 10:
        wall = arrays['js_t'][-1] - arrays['js_t'][0]
        sim = arrays['js_stamp'][-1] - arrays['js_stamp'][0]
        rtf = float(sim / wall) if wall > 0 else np.nan
    acc = np.nan
    if len(arrays.get('probs', [])) and len(arrays.get('true_label', [])):
        n = min(len(arrays['probs']), len(arrays['true_label']))
        acc = float(np.mean(np.argmax(arrays['probs'][:n], 1) == arrays['true_label'][:n]))
    manifest = dict(manifest)
    manifest.update(n_messages={k[:-2]: int(len(v)) for k, v in arrays.items() if k.endswith('_t')},
                    duration_s=dur, rtf=rtf, decision_acc=acc,
                    host=socket.gethostname(), saved=time.strftime('%Y-%m-%dT%H:%M:%S'))
    (out_dir / 'manifest.json').write_text(json.dumps(manifest, indent=2, default=_json))
    runs_dir = Path(runs_dir) if runs_dir else out_dir.parent.parent
    append_index(runs_dir / 'index.csv', dict(
        session_id=out_dir.name, created=manifest['saved'], source=manifest.get('source', ''),
        split=manifest.get('split', ''), condition=manifest.get('condition', ''),
        subject=manifest.get('subject', ''), run=manifest.get('run', ''),
        seed=manifest.get('seed', ''), decoder_model=Path(str(manifest.get('decoder_model', ''))).name,
        duration_s=f'{dur:.1f}', n_cmd=n_cmd, n_js=n_js,
        rtf='' if np.isnan(rtf) else f'{rtf:.3f}', decision_acc='' if np.isnan(acc) else f'{acc:.3f}',
        git_commit=manifest.get('git_commit', ''), notes=manifest.get('notes', '')))
    return out_dir


def _json(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return None if np.isnan(o) else float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return str(o)


def append_index(path, row):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with open(path, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=INDEX_FIELDS, extrasaction='ignore')
        if new:
            w.writeheader()
        w.writerow(row)


def append_jsonl(path, record):
    """Training / evaluation job log: one JSON object per line."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'a') as f:
        f.write(json.dumps(record, default=_json) + '\n')


# ----------------------------------------------------------------- loading
def load_session(path):
    path = Path(path)
    m = json.loads((path / 'manifest.json').read_text())
    with np.load(path / 'streams.npz') as z:
        s = {k: z[k] for k in z.files}
    m['path'] = str(path)
    m['session_id'] = path.name
    return m, s


def has_synthetic_jitter(m):
    """True if a session manifest records any injected (synthetic) jitter."""
    inj = m.get('injection') or {}
    return bool(m.get('synthetic_jitter', False)) or any(
        float(v or 0) for k, v in inj.items() if k not in ('seed', 'speed'))


def find_sessions(sim_dir, split=None, condition=None, subject=None, source=None,
                  min_version=PIPELINE_VERSION):
    out, old = [], 0
    for p in sorted(Path(sim_dir).glob('*/manifest.json')):
        m = json.loads(p.read_text())
        if int(m.get('pipeline_version', 1)) < min_version or has_synthetic_jitter(m):
            old += 1
            continue
        if (split and m.get('split') != split) or (condition and m.get('condition') != condition) \
                or (subject and int(m.get('subject', -1)) != int(subject)) \
                or (source and m.get('source') != source):
            continue
        if not (p.parent / 'streams.npz').exists():
            continue
        out.append(p.parent)
    if old:
        print(f'  (skipped {old} old session(s) with SYNTHETIC injected jitter / pre-v{min_version}; '
              f'move them out of {sim_dir} to silence this)')
    return out


def stage_input(s):
    """The command stream the controller-side stage (reducer / mitigator)
    receives: the mapper's real-decoder command /bci/cmd_clean. Falls back to
    /bci/cmd_jittered (pre-v3 logs) or the controller topic."""
    for k in ('cmd_jittered', 'cmd_clean', 'cmd_ctrl'):
        if len(s.get(k + '_t', [])):
            return s[k + '_t'], s[k]
    return np.zeros(0), np.zeros((0, 6))


def message_sequence(s):
    """(cmd (n,6), new_probs list, t (n,)) exactly as the live mitigator sees it:
    one step per mapper command, carrying any decision that arrived since the
    previous command."""
    t_cmd, cmd = stage_input(s)
    t_p, P = s['probs_t'], s['probs']
    k = np.searchsorted(t_p, t_cmd, side='right')        # decisions received by each cmd
    new = [None] * len(t_cmd)
    prev = 0
    for i, ki in enumerate(k):
        if ki > prev:
            new[i] = P[ki - 1]
            prev = ki
    return cmd, new, t_cmd


def zoh(t_src, x_src, t, fill):
    """Zero-order hold of an event stream onto times t."""
    idx = np.searchsorted(t_src, t, side='right') - 1
    out = np.empty((len(t),) + np.shape(x_src)[1:], dtype=np.asarray(x_src).dtype if len(x_src) else float)
    if len(x_src) == 0:
        out[...] = fill
        return out
    ok = idx >= 0
    out[~ok] = fill
    out[ok] = np.asarray(x_src)[idx[ok]]
    return out


def aligned(s, fs=CMD_HZ, t0=None, t1=None):
    """Resample a session onto a uniform fs grid spanning the controller commands.

    Returns dict(t, truth, cmd_ctrl, cmd_clean, cmd_in, js_vel, js_pos, probs).
    cmd_in = what the reducer / mitigator received (stage_input)."""
    tc = s['cmd_ctrl_t']
    t0 = tc[0] if t0 is None else t0
    t1 = tc[-1] if t1 is None else t1
    t = np.arange(t0, t1, 1.0 / fs)
    tj, cj = stage_input(s)
    out = dict(
        t=t,
        truth=zoh(s['true_label_t'], s['true_label'], t, 4).astype(int),
        cmd_ctrl=zoh(tc, s['cmd_ctrl'], t, 0.0),
        cmd_clean=zoh(s['cmd_clean_t'], s['cmd_clean'], t, 0.0),
        cmd_in=zoh(tj, cj, t, 0.0),
        probs=zoh(s['probs_t'], s['probs'], t, 0.0),
    )
    if len(s.get('js_t', [])) > 1:
        out['js_vel'] = np.stack([np.interp(t, s['js_t'], s['js_vel'][:, j]) for j in range(6)], 1)
        out['js_pos'] = np.stack([np.interp(t, s['js_t'], s['js_pos'][:, j]) for j in range(6)], 1)
    return out


def active_span(s, pad_s=0.0):
    """Time span during which the decoder was publishing (the replayed run)."""
    tp = s['probs_t']
    return float(tp[0] - pad_s), float(tp[-1] + pad_s)


def env_or(name, default):
    return os.environ.get(name, default)
