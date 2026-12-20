#!/usr/bin/env python3
"""Phase 1 noise figure: power spectra of the raw EEG for a sample of subjects.

For each subject (default S001-S010) it loads the raw EDFs (no filtering) and
computes Welch PSDs (2 s windows, 50 % overlap) for
  R01 eyes-open baseline, R02 eyes-closed baseline, and one executed task run (R03)
on motor channels (C3, Cz, C4) and frontal channels (Fp1, Fp2, where EOG / blinks
show up as low-frequency power). It reports per subject: the 60 Hz line-noise peak
(ratio of power at 59.5-60.5 Hz to 55-58 + 62-65 Hz), the alpha peak frequency
and power ratio eyes-closed / eyes-open (8-13 Hz, motor channels), and the
broadband 30-70 Hz power (EMG proxy). Figure: mean log PSD across subjects with
the decoder band (8-30 Hz) and 60 Hz marked.

  python3 scripts/psd_figure.py [--subjects 1 2 3 ...]
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

try:
    import bci_pipeline  # noqa: F401
except ModuleNotFoundError:
    raise SystemExit('bci_pipeline not found. Run first:\n'
                     '  source /opt/ros/lyrical/setup.bash && source ~/ur3-sim-jitter-reduction/install/setup.bash')
from bci_pipeline.eeg_common import load_run

REPO = Path.home() / 'ur3-sim-jitter-reduction'
MOTOR, FRONT = ['C3', 'Cz', 'C4'], ['Fp1', 'Fp2']
RUNS = {1: 'R01 eyes open', 2: 'R02 eyes closed', 3: 'R03 executed task'}


def band(f, P, lo, hi):
    sel = (f >= lo) & (f <= hi)
    return float(P[sel].mean())


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subjects', type=int, nargs='*', default=list(range(1, 11)))
    args = ap.parse_args()
    import mne
    from scipy.signal import welch
    mne.set_log_level('ERROR')
    data_dir = str(REPO / 'data')
    out_dir = REPO / 'results' / 'psd'
    out_dir.mkdir(parents=True, exist_ok=True)
    psd = {r: {'motor': [], 'front': []} for r in RUNS}
    rows, f = [], None
    for subj in args.subjects:
        row = dict(subject=f'S{subj:03d}')
        for r in RUNS:
            raw = load_run(data_dir, subj, r)
            fs = raw.info['sfreq']
            for grp, chs in (('motor', MOTOR), ('front', FRONT)):
                x = raw.get_data(picks=chs) * 1e6       # uV
                f, P = welch(x, fs=fs, nperseg=int(2 * fs), noverlap=int(fs))
                P = P.mean(0)
                psd[r][grp].append(P)
                if grp == 'motor':
                    row[f'R{r:02d}_line60_ratio'] = band(f, P, 59.5, 60.5) / np.mean(
                        [band(f, P, 55, 58), band(f, P, 62, 65)])
                    row[f'R{r:02d}_alpha_power'] = band(f, P, 8, 13)
                    row[f'R{r:02d}_alpha_peak_hz'] = float(f[(f >= 7) & (f <= 14)][np.argmax(P[(f >= 7) & (f <= 14)])])
                    row[f'R{r:02d}_hf_30_70'] = band(f, P, 30, 58)
                else:
                    row[f'R{r:02d}_front_lowfreq_1_4'] = band(f, P, 1, 4)
        row['alpha_closed_over_open'] = row['R02_alpha_power'] / row['R01_alpha_power']
        rows.append(row)
        print(f'  {row["subject"]}: 60 Hz line ratio R01 {row["R01_line60_ratio"]:.1f}  alpha closed/open '
              f'{row["alpha_closed_over_open"]:.2f}  alpha peak R02 {row["R02_alpha_peak_hz"]:.1f} Hz')

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    colors = {1: '#2e6fbb', 2: '#d1495b', 3: '#3a7d44'}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    for ax, grp, title in zip(axes, ('motor', 'front'), ('Motor channels (C3, Cz, C4)', 'Frontal channels (Fp1, Fp2)')):
        for r, lab in RUNS.items():
            m = np.log10(np.mean(psd[r][grp], 0))
            ax.plot(f, m, color=colors[r], lw=1.4, label=lab)
        ax.axvspan(8, 30, color='#999999', alpha=0.12, lw=0, label='decoder band 8-30 Hz')
        ax.axvline(60, color='#555555', lw=0.8, ls='--')
        ax.set_xlim(0.5, 75)
        ax.set_xlabel('frequency (Hz)')
        ax.set_title(title, loc='left', fontsize=10)
        ax.spines[['top', 'right']].set_visible(False)
    axes[0].set_ylabel('log10 power (uV^2/Hz)')
    axes[0].legend(frameon=False, fontsize=8)
    fig.suptitle(f'Raw EEG power spectra, mean of {len(rows)} subjects (PhysioNet EEGMMIDB, no filtering). '
                 'Dashed line: 60 Hz mains.', x=0.01, ha='left', fontsize=10)
    fig.tight_layout()
    fig.savefig(out_dir / 'fig1_psd.png', dpi=150)
    fig.savefig(out_dir / 'fig1_psd.svg')
    plt.close(fig)

    mean = lambda k: float(np.mean([r[k] for r in rows]))
    L = ['# Phase 1 noise check: raw EEG power spectra', '',
         f'Subjects: {", ".join(r["subject"] for r in rows)}. Raw EDF data (no filtering), Welch PSD, 2 s windows. '
         'Figure: `fig1_psd.png`.', '',
         '| subject | 60 Hz line ratio R01 | 60 Hz line ratio R03 | alpha peak R02 (Hz) | alpha power closed / open | '
         '30-58 Hz power R03 (uV^2/Hz) | frontal 1-4 Hz R03 (uV^2/Hz) |', '|---|---|---|---|---|---|---|']
    for r in rows:
        L.append(f'| {r["subject"]} | {r["R01_line60_ratio"]:.1f} | {r["R03_line60_ratio"]:.1f} | '
                 f'{r["R02_alpha_peak_hz"]:.1f} | {r["alpha_closed_over_open"]:.2f} | {r["R03_hf_30_70"]:.3f} | '
                 f'{r["R03_front_lowfreq_1_4"]:.1f} |')
    L.append(f'| **mean** | {mean("R01_line60_ratio"):.1f} | {mean("R03_line60_ratio"):.1f} | '
             f'{mean("R02_alpha_peak_hz"):.1f} | {mean("alpha_closed_over_open"):.2f} | {mean("R03_hf_30_70"):.3f} | '
             f'{mean("R03_front_lowfreq_1_4"):.1f} |')
    L += ['', 'Line ratio = mean power at 59.5-60.5 Hz over the mean of 55-58 and 62-65 Hz (1 = no line peak). '
          'It supports the 60 Hz notch used for this dataset. Alpha closed/open > 1 is the expected eyes-closed '
          'alpha increase and is the reason R02 false activations need the eyes-closed caveat. Frontal 1-4 Hz power '
          'is a rough EOG / blink indicator.']
    (out_dir / 'summary.md').write_text('\n'.join(L) + '\n')
    (out_dir / 'summary.json').write_text(json.dumps(dict(rows=rows, created=time.strftime('%Y-%m-%dT%H:%M:%S')),
                                                     indent=1))
    print(f'figure -> {out_dir / "fig1_psd.png"}\nreport -> {out_dir / "summary.md"}')


if __name__ == '__main__':
    main()
