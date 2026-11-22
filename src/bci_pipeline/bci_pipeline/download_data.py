"""Download PhysioNet EEGMMIDB (all 14 runs per subject) into the repo's data/.

  ros2 run bci_pipeline download_data                    # S001, runs 1-14 (~35 MB)
  ros2 run bci_pipeline download_data --subjects 1 2 3   # several subjects
  ros2 run bci_pipeline download_data --all-subjects     # all 109 (~3.4 GB)

Files land in data/MNE-eegbci-data/files/eegmmidb/1.0.0/S###/S###R##.edf.
Already-downloaded files are skipped.
"""
import argparse

from bci_pipeline.eeg_common import (ALL_RUNS, DEFAULT_DATA_DIR,
                                     EXCLUDED_SUBJECTS, run_kind)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--subjects', type=int, nargs='+', default=[1])
    ap.add_argument('--all-subjects', action='store_true',
                    help='download subjects 1-109 (skips 88, 92, 100)')
    ap.add_argument('--runs', type=int, nargs='+', default=ALL_RUNS)
    ap.add_argument('--data-dir', default=str(DEFAULT_DATA_DIR))
    args = ap.parse_args()

    from mne.datasets import eegbci

    subjects = range(1, 110) if args.all_subjects else args.subjects
    for s in subjects:
        if s in EXCLUDED_SUBJECTS:
            print(f'skip S{s:03d} (known bad recording)')
            continue
        paths = eegbci.load_data(s, args.runs, path=args.data_dir,
                                 update_path=False, verbose='ERROR')
        for run, p in zip(args.runs, paths):
            task, kind = run_kind(run)
            print(f'S{s:03d} R{run:02d}  {task:<11} {kind:<9} {p}')
    print(f'Done -> {args.data_dir}')


if __name__ == '__main__':
    main()
