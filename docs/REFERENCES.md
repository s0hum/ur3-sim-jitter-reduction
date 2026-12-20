# References

Tracking file for every source the project cites or depends on. Put it at `docs/REFERENCES.md`; BibTeX for all entries is in `references.bib` (same keys).

Status: **ok** = citation checked against the publisher/DOI. **verify** = likely the right paper, confirm before citing. **todo** = still missing details.

Last updated: 2026-12-20 (Research Plan v3).

---

## 1. Dataset

| Key | Citation | Used for | Status |
|---|---|---|---|
| `schalk2004bci2000` | Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng.* 2004;51(6):1034–1043. doi:10.1109/TBME.2004.827072 | Original EEGMMIDB recording system. Required citation for the dataset. | ok |
| `goldberger2000physionet` | Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. *Circulation.* 2000;101(23):e215–e220. doi:10.1161/01.CIR.101.23.e215 | Required PhysioNet citation. | ok |
| `eegmmidb` | Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. EEG Motor Movement/Imagery Dataset (version 1.0.0). PhysioNet; 2009. doi:10.13026/C28G6P. https://physionet.org/content/eegmmidb/1.0.0/ | The only data source (v3 rule). Cite in Methods and Data Availability. | ok |

## 2. Motion / smoothness metrics

| Key | Citation | Used for | Status |
|---|---|---|---|
| `balasubramanian2012sparc` | Balasubramanian S, Melendez-Calderon A, Burdet E. A robust and sensitive metric for quantifying movement smoothness. *IEEE Trans Biomed Eng.* 2012;59(8):2126–2136. doi:10.1109/TBME.2011.2179545 | SPARC definition. | ok |
| `balasubramanian2015smoothness` | Balasubramanian S, Melendez-Calderon A, Roby-Brami A, Burdet E. On the analysis of movement smoothness. *J NeuroEng Rehabil.* 2015;12:112. doi:10.1186/s12984-015-0090-9 | SPARC and LDLJ; recommendations for smoothness analysis. | ok |
| `hogan2009sensitivity` | Hogan N, Sternad D. Sensitivity of smoothness measures to movement duration, amplitude, and arrests. *J Mot Behav.* 2009;41(6):529–534. doi:10.3200/35-09-004-RC | Dimensionless jerk (basis of LDLJ). | ok |
| `mohamedrefai2021smoothness` | Mohamed Refai MI, Saes M, Scheltinga BL, et al. Smoothness metrics for reaching performance after stroke. Part 1: which one to choose? *J NeuroEng Rehabil.* 2021;18:154. doi:10.1186/s12984-021-00949-6 | Metric validation (SPARC recommended). Plan v3 says "Saes et al. 2021": this Part 1 paper is the validation one. | ok |
| `saes2021smoothness` | Saes M, Mohamed Refai MI, van Kordelaar J, et al. Smoothness metric during reach-to-grasp after stroke: part 2. Longitudinal association with motor impairment. *J NeuroEng Rehabil.* 2021;18:144. doi:10.1186/s12984-021-00937-w | Companion paper; cite only if needed. | ok |

## 3. Decoder and signal processing

| Key | Citation | Used for | Status |
|---|---|---|---|
| `ramoser2000csp` | Ramoser H, Müller-Gerking J, Pfurtscheller G. Optimal spatial filtering of single trial EEG during imagined hand movement. *IEEE Trans Rehabil Eng.* 2000;8(4):441–446. doi:10.1109/86.895946 | CSP (Phase 2 decoder). | ok |
| `barachant2012riemann` | Barachant A, Bonnet S, Congedo M, Jutten C. Multiclass brain–computer interface classification by Riemannian geometry. *IEEE Trans Biomed Eng.* 2012;59(4):920–928. doi:10.1109/TBME.2011.2172210 | Only if the optional Riemannian decoder is run. | ok |
| `gramfort2013mne` | Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci.* 2013;7:267. doi:10.3389/fnins.2013.00267 | EEG loading/preprocessing (if MNE is used in the repo). | ok |
| `pedregosa2011sklearn` | Pedregosa F, Varoquaux G, Gramfort A, et al. Scikit-learn: machine learning in Python. *J Mach Learn Res.* 2011;12:2825–2830. | LDA / learned model (if scikit-learn is used). | ok |

## 4. Related work to cite and distinguish

| Key | Citation | How we differ | Status |
|---|---|---|---|
| `freer2020mindgrasp` | Freer D, Yang G-Z. MIndGrasp: a new training and testing framework for motor imagery based 3-dimensional assistive robotic control. arXiv:2003.00369; 2020. | Simulated MI-BCI arm, but no measurement of decoder-error-to-motion propagation. | ok (check for a published journal version) |
| `song2022asynchronous` | Song M, Jeong H, Kim J, Jang S-H, Kim J. An EEG-based asynchronous MI-BCI system to reduce false positives with a small number of channels for neurorehabilitation: a pilot study. *Front Neurorobot.* 2022;16:971547. doi:10.3389/fnbot.2022.971547 | False activations in asynchronous BCI: cite as settled background. | verify (confirm this is the "Song 2022" meant in Plan v2/v3) |
| `kim2020asynchronous` | Kim et al. 2020 (asynchronous BCI / false activations). | Same as above. | **todo**: find the exact paper; not identified yet |
| `shared_control_tbd` | Shared-control BCI arm literature (1–2 representative papers). | We contribute measurement, not shared autonomy. | **todo** |

## 5. Software and simulation

| Key | Citation | Used for | Status |
|---|---|---|---|
| `macenski2022ros2` | Macenski S, Foote T, Gerkey B, Lalancette C, Woodall W. Robot Operating System 2: design, architecture, and uses in the wild. *Sci Robot.* 2022;7(66):eabm6074. doi:10.1126/scirobotics.abm6074 | ROS 2 (Lyrical). | ok |
| `gazebo_harmonic` | Open Robotics. Gazebo Harmonic. https://gazebosim.org | Physics simulator. Cite as software (no paper). | ok |
| `ur3_ros2` | Universal Robots. Universal_Robots_ROS2_Description / Driver. https://github.com/UniversalRobots | UR3 model and description. Pin the version/commit used. | todo (add version) |

## 6. Write-up format

| Key | Citation | Used for | Status |
|---|---|---|---|
| `template_bmc2025` | Paper Dr. Chakraborty shared as the report template. BMC Bioinformatics 2025. doi:10.1186/s12859-025-06232-y. https://link.springer.com/article/10.1186/s12859-025-06232-y | Section structure only (abstract → … → data availability → references). Not a content citation. | todo (fill in title/authors; page didn't load) |

---

## Open items

- [ ] Literature review: mentor asked for **6–10 papers** in the introduction (2026-11-22 call). Sections 2 and 4 currently cover ~6; add the shared-control paper(s) and the Kim 2020 paper.
- [ ] Before writing "first" anywhere: run the IEEE Xplore + Scopus full-text search (Plan v3 §2) and log the query strings and date here.
- [ ] Liu 2024 (stroke) and BCI Competition IV 2a/2b are **out** under v3. Do not cite them as data sources.
- [ ] Pin exact software versions (ROS 2, Gazebo, UR packages, Python libs) to match `docs/DATA_PROVENANCE.md` commit `cd2cf10`.

## Literature search log

| Date | Database | Query | Hits | Notes |
|---|---|---|---|---|
| | | | | |
