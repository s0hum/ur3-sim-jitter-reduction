#!/usr/bin/env python3
"""Check that a run_subjects_twin.sh run logged everything correctly.

Usage: python3 scripts/check_twin_logs.py RUNS_DIR MODELS_DIR TWIN_MODELS_DIR RESULTS_DIR SUBJECT [SUBJECT ...]

For every subject it checks
  sessions   runs*/sim/*/  - 5 train (raw) + 6 test (raw/reduced/learned x 2 runs),
             manifest says pipeline v3, real decoder output, no synthetic jitter,
             streams.npz has every stream, timestamps increase, lengths match,
             no NaN, labels 0-4, probabilities sum to 1, arm actually moved
  run logs   index.csv (one row per session), train_log.jsonl, eval_log.jsonl,
             a subjects_*.log console log
  models     decoder, reducer and learned mitigator files exist, are tagged
             real-data only and were tuned with the movement limit (min_move)
  results    sim_mitigation / sim_stats json + md, with the new primary metrics
             (dir_precision, cue_moving_pct) present and finite for raw /
             reduced / learned
  summary    summary.md/json/png with the primary metrics and Holm p values
Exit code 0 = all good, 1 = something is wrong (every problem is listed).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

STREAMS = ['probs_t', 'probs', 'true_label_t', 'true_label', 'cmd_clean_t', 'cmd_clean',
           'cmd_ctrl_t', 'cmd_ctrl', 'js_t', 'js_pos', 'js_vel']
EXPECTED = {('train', 'raw'): 5, ('test', 'raw'): 2, ('test', 'reduced'): 2, ('test', 'learned'): 2}
NEW_METRICS = ('correct_pct', 'dir_precision', 'cue_moving_pct', 'latency_s')

problems, n_checks = [], 0


def check(ok, msg):
    global n_checks
    n_checks += 1
    if not ok:
        problems.append(msg)
    return ok


def real_tagged(p):
    return p.get('jitter_source') == 'real_decoder_output' and p.get('synthetic_jitter') is False


def check_session(d):
    m = json.loads((d / 'manifest.json').read_text())
    tag = d.name
    check(m.get('pipeline_version') == 3, f'{tag}: pipeline_version {m.get("pipeline_version")} != 3')
    check(real_tagged(m), f'{tag}: manifest not tagged real_decoder_output / synthetic_jitter false')
    check(not m.get('injection'), f'{tag}: manifest has an injection block')
    z = np.load(d / 'streams.npz')
    for k in STREAMS:
        if not check(k in z.files, f'{tag}: streams.npz missing {k}'):
            return m
    for base in ('probs', 'true_label', 'cmd_clean', 'cmd_ctrl'):
        t, x = z[base + '_t'], z[base]
        check(len(t) > 0, f'{tag}: {base} is empty')
        check(len(t) == len(x), f'{tag}: {base} has {len(t)} timestamps but {len(x)} samples')
        check(np.all(np.diff(t) >= 0), f'{tag}: {base} timestamps go backwards')
        check(np.all(np.isfinite(x)), f'{tag}: {base} has NaN/inf')
    check(len(z['js_t']) == len(z['js_vel']) == len(z['js_pos']) > 0, f'{tag}: joint_states lengths')
    check(np.all(np.isfinite(z['js_vel'])), f'{tag}: joint velocities have NaN/inf')
    lab = z['true_label']
    check(set(np.unique(lab)) <= {0, 1, 2, 3, 4}, f'{tag}: labels outside 0-4: {np.unique(lab)}')
    check(np.allclose(z['probs'].sum(1), 1, atol=1e-3), f'{tag}: decoder probabilities do not sum to 1')
    check(abs(len(z['probs']) - len(lab)) <= 2, f'{tag}: {len(z["probs"])} decisions vs {len(lab)} labels')
    # 50 Hz commands for the whole run, and the arm really moved
    dur = z['cmd_ctrl_t'][-1] - z['cmd_ctrl_t'][0]
    check(abs(len(z['cmd_ctrl']) / max(dur, 1e-9) - 50) < 5, f'{tag}: command rate is not ~50 Hz')
    check(np.abs(z['js_vel']).max() > 0.01, f'{tag}: the arm never moved')
    if m['condition'] == 'raw':
        check(np.allclose(z['cmd_ctrl'], z['cmd_clean']),
              f'{tag}: raw condition but controller command != decoder command')
    n = m.get('n_messages', {})
    check(n.get('cmd_ctrl', len(z['cmd_ctrl'])) == len(z['cmd_ctrl']), f'{tag}: n_messages mismatch')
    return m


def main():
    if len(sys.argv) < 6:
        raise SystemExit(__doc__)
    runs, models, twin_models, results = map(Path, sys.argv[1:5])
    subjects = [int(s) for s in sys.argv[5:]]

    manifests = []
    for d in sorted((runs / 'sim').glob('*/')):
        if (d / 'manifest.json').exists():
            manifests.append(check_session(d))
    index = list(csv.DictReader(open(runs / 'index.csv'))) if (runs / 'index.csv').exists() else []
    check(len(index) > 0, f'{runs}/index.csv missing or empty')
    for name in ('train_log.jsonl', 'eval_log.jsonl'):
        p = runs / name
        if check(p.exists(), f'{p} missing'):
            for i, line in enumerate(p.read_text().splitlines()):
                try:
                    json.loads(line)
                except ValueError:
                    check(False, f'{p} line {i + 1} is not valid JSON')
    check(any((runs / 'logs').glob('subjects_*.log')), f'no console log in {runs}/logs')

    for s in subjects:
        s3 = f'S{s:03d}'
        mine = [m for m in manifests if int(m['subject']) == s]
        for (split, cond), want in EXPECTED.items():
            got = sum(m['split'] == split and m['condition'] == cond for m in mine)
            check(got == want, f'{s3}: {got} {split}/{cond} sessions, expected {want}')
        check(len({(m['split'], m['condition'], m['run']) for m in mine}) == len(mine),
              f'{s3}: duplicate sessions (same split/condition/run twice)')
        check(sum(int(r.get('subject', -1)) == s for r in index) >= len(mine),
              f'{s3}: index.csv has fewer rows than sessions')

        check((models / f'csp_lda_{s3}.joblib').exists(), f'{s3}: decoder missing')
        for p in (models / f'jitter_reducer_{s3}.json', twin_models / f'jitter_mitigator_{s3}.json'):
            if check(p.exists(), f'{p.name} missing'):
                j = json.loads(p.read_text())
                check(real_tagged(j), f'{p.name}: not tagged real-data only')
                check('min_move' in json.dumps(j), f'{p.name}: not tuned with the movement limit')

        out = results / s3
        for f in (f'sim_mitigation_{s3}.json', f'sim_mitigation_{s3}.md',
                  f'sim_stats_{s3}.json', f'sim_stats_{s3}.md'):
            check((out / f).exists(), f'{s3}: {f} missing')
        mj = out / f'sim_mitigation_{s3}.json'
        if mj.exists():
            cl = json.loads(mj.read_text()).get('closed_loop', {})
            for c in ('raw', 'reduced', 'learned'):
                meas = cl.get(c, {}).get('measured')
                if not check(meas is not None, f'{s3}: no measured results for {c}'):
                    continue
                for k in NEW_METRICS:
                    v = meas.get(k, [np.nan])[0]
                    check(k in meas, f'{s3}/{c}: metric {k} not logged')
                    if k != 'latency_s':          # latency is NaN if no cue was ever reached
                        check(v is not None and np.isfinite(v), f'{s3}/{c}: {k} is {v}')
        sj = out / f'sim_stats_{s3}.json'
        if sj.exists():
            check('dir_precision' in sj.read_text(), f'{s3}: sim_stats has no dir_precision')

    for f in ('summary.md', 'summary.json', 'summary.png'):
        check((results / f).exists(), f'{results}/{f} missing')
    if (results / 'summary.md').exists():
        md = (results / 'summary.md').read_text()
        check('direction precision' in md, 'summary.md: no direction precision column')
        check('Holm p' in md, 'summary.md: no Holm p column')
        for s in subjects:
            check(f'S{s:03d}' in md, f'summary.md: S{s:03d} missing')

    print(f'{n_checks} checks, {len(problems)} problems')
    for p in problems:
        print('  FAIL', p)
    print('LOGGING OK' if not problems else 'LOGGING HAS PROBLEMS')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
