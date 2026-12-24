# References

Works cited by the paper or used by this software. BibTeX entries with the same keys are provided in `references.bib`.

---

## 1. Dataset

| Key | Citation | Used for |
|---|---|---|
| `schalk2004bci2000` | Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Trans Biomed Eng.* 2004;51(6):1034–1043. doi:10.1109/TBME.2004.827072 | Original EEGMMIDB recording system. Required citation for the dataset. |
| `goldberger2000physionet` | Goldberger AL, Amaral LAN, Glass L, et al. PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. *Circulation.* 2000;101(23):e215–e220. doi:10.1161/01.CIR.101.23.e215 | Required PhysioNet citation. |
| `eegmmidb` | Schalk G, McFarland DJ, Hinterberger T, Birbaumer N, Wolpaw JR. EEG Motor Movement/Imagery Dataset (version 1.0.0). PhysioNet; 2009. doi:10.13026/C28G6P. https://physionet.org/content/eegmmidb/1.0.0/ | Sole data source. Cite in Methods and Data Availability. |

## 2. Motion / smoothness metrics

| Key | Citation | Used for |
|---|---|---|
| `balasubramanian2012sparc` | Balasubramanian S, Melendez-Calderon A, Burdet E. A robust and sensitive metric for quantifying movement smoothness. *IEEE Trans Biomed Eng.* 2012;59(8):2126–2136. doi:10.1109/TBME.2011.2179545 | SPARC definition. |
| `balasubramanian2015smoothness` | Balasubramanian S, Melendez-Calderon A, Roby-Brami A, Burdet E. On the analysis of movement smoothness. *J NeuroEng Rehabil.* 2015;12:112. doi:10.1186/s12984-015-0090-9 | SPARC and LDLJ; recommendations for smoothness analysis. |
| `hogan2009sensitivity` | Hogan N, Sternad D. Sensitivity of smoothness measures to movement duration, amplitude, and arrests. *J Mot Behav.* 2009;41(6):529–534. doi:10.3200/35-09-004-RC | Dimensionless jerk (basis of LDLJ). |
| `mohamedrefai2021smoothness` | Mohamed Refai MI, Saes M, Scheltinga BL, et al. Smoothness metrics for reaching performance after stroke. Part 1: which one to choose? *J NeuroEng Rehabil.* 2021;18:154. doi:10.1186/s12984-021-00949-6 | Metric validation (SPARC recommended). |
| `saes2021smoothness` | Saes M, Mohamed Refai MI, van Kordelaar J, et al. Smoothness metric during reach-to-grasp after stroke: part 2. Longitudinal association with motor impairment. *J NeuroEng Rehabil.* 2021;18:144. doi:10.1186/s12984-021-00937-w | Companion paper; cite only if needed. |

## 3. Decoder and signal processing

| Key | Citation | Used for |
|---|---|---|
| `ramoser2000csp` | Ramoser H, Müller-Gerking J, Pfurtscheller G. Optimal spatial filtering of single trial EEG during imagined hand movement. *IEEE Trans Rehabil Eng.* 2000;8(4):441–446. doi:10.1109/86.895946 | CSP decoder. |
| `barachant2012riemann` | Barachant A, Bonnet S, Congedo M, Jutten C. Multiclass brain–computer interface classification by Riemannian geometry. *IEEE Trans Biomed Eng.* 2012;59(4):920–928. doi:10.1109/TBME.2011.2172210 | Riemannian classification (related work). |
| `gramfort2013mne` | Gramfort A, Luessi M, Larson E, et al. MEG and EEG data analysis with MNE-Python. *Front Neurosci.* 2013;7:267. doi:10.3389/fnins.2013.00267 | EEG loading and preprocessing. |
| `pedregosa2011sklearn` | Pedregosa F, Varoquaux G, Gramfort A, et al. Scikit-learn: machine learning in Python. *J Mach Learn Res.* 2011;12:2825–2830. | LDA and the learned mitigator. |

## 4. Related work to cite and distinguish

| Key | Citation | How we differ |
|---|---|---|
| `freer2020mindgrasp` | Freer D, Yang G-Z. MIndGrasp: a new training and testing framework for motor imagery based 3-dimensional assistive robotic control. arXiv:2003.00369; 2020. | Simulated MI-BCI arm, but no measurement of decoder-error-to-motion propagation. |
| `song2022asynchronous` | Song M, Jeong H, Kim J, Jang S-H, Kim J. An EEG-based asynchronous MI-BCI system to reduce false positives with a small number of channels for neurorehabilitation: a pilot study. *Front Neurorobot.* 2022;16:971547. doi:10.3389/fnbot.2022.971547 | False activations in asynchronous BCI: cite as settled background. |

## 5. Software and simulation

| Key | Citation | Used for |
|---|---|---|
| `macenski2022ros2` | Macenski S, Foote T, Gerkey B, Lalancette C, Woodall W. Robot Operating System 2: design, architecture, and uses in the wild. *Sci Robot.* 2022;7(66):eabm6074. doi:10.1126/scirobotics.abm6074 | ROS 2 (Lyrical). |
| `gazebo_harmonic` | Open Robotics. Gazebo Harmonic. https://gazebosim.org | Physics simulator. Cite as software (no paper). |
