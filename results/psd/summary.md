# Phase 1 noise check: raw EEG power spectra

Subjects: S001, S002, S003, S004, S005, S006, S007, S008, S009, S010. Raw EDF data (no filtering), Welch PSD, 2 s windows. Figure: `fig1_psd.png`.

| subject | 60 Hz line ratio R01 | 60 Hz line ratio R03 | alpha peak R02 (Hz) | alpha power closed / open | 30-58 Hz power R03 (uV^2/Hz) | frontal 1-4 Hz R03 (uV^2/Hz) |
|---|---|---|---|---|---|---|
| S001 | 1.4 | 1.5 | 10.0 | 3.12 | 2.296 | 1979.2 |
| S002 | 1.0 | 0.9 | 11.0 | 3.79 | 2.335 | 334.5 |
| S003 | 2.3 | 1.8 | 10.5 | 1.89 | 4.958 | 3242.9 |
| S004 | 41.5 | 27.8 | 10.5 | 2.92 | 0.443 | 683.0 |
| S005 | 5759.8 | 7137.1 | 7.5 | 1.28 | 0.527 | 360.9 |
| S006 | 153.2 | 146.5 | 7.0 | 1.12 | 0.798 | 578.0 |
| S007 | 2740.7 | 3312.8 | 11.5 | 1.95 | 0.838 | 1466.0 |
| S008 | 3.9 | 3.1 | 9.5 | 4.13 | 1.151 | 888.3 |
| S009 | 20.7 | 7.8 | 9.0 | 1.48 | 34.868 | 12940.6 |
| S010 | 15.6 | 13.8 | 9.5 | 3.06 | 1.552 | 1327.3 |
| **mean** | 874.0 | 1065.3 | 9.6 | 2.47 | 4.977 | 2380.1 |

Line ratio = mean power at 59.5-60.5 Hz over the mean of 55-58 and 62-65 Hz (1 = no line peak). It supports the 60 Hz notch used for this dataset. Alpha closed/open > 1 is the expected eyes-closed alpha increase and is the reason R02 false activations need the eyes-closed caveat. Frontal 1-4 Hz power is a rough EOG / blink indicator.
