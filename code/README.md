[Home](../README.md)  /  [News](../guide/updates.md)  /  [Papers](../papers/README.md)  /  [Datasets](../datasets/README.md)  /  **Code**  /  [Review guide](../guide/README.md)

# Code

Open a repository via the project name. Projects include implementations, processing tools and research previews. Availability and reuse terms vary. A link indicates neither replication nor endorsement.

A linked paper identifies a documented relationship. A dash indicates a stand-alone resource.

<a name="01-surface-firn"></a>

## Surface & shallow firn · 2

§III-A · Table III  /  [Papers (16)](../papers/01-surface-firn/README.md) ·  [Datasets (4)](../datasets/01-surface-firn/README.md) ·  [Code (2)](../code/01-surface-firn/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[Ice layer tracking ↗](https://github.com/BinaLab/ice-layer-tracking)**<br>BinaLab | Training and evaluation routines for snow accumulation layer tracing. Varshney et al. identify this repository at the end of the introduction. | [Varshney (2021)](../papers/01-surface-firn/2021-snow-accumulation.md) |
| **[GreenTrACS ↗](https://github.com/tatemeehan/GreenTrACS_MxRadar)**<br>tatemeehan  ·  MATLAB | Multi-channel radar processing for snow and firn depth, density and accumulation in Greenland. | — |

<a name="02-englacial-layers"></a>

## Englacial layers & internal structures · 3

§III-B · Table IV  /  [Papers (16)](../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../datasets/02-englacial-layers/README.md) ·  [Code (3)](../code/02-englacial-layers/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[ARESELP ↗](https://github.com/xiongsiting/ARESELP)**<br>xiongsiting  ·  MATLAB | Trace internal layers in MCoRDS radargrams. The paper demonstrates the method in northwest Greenland. | [Xiong (2018)](../papers/02-englacial-layers/2018-areselp.md) |
| **[MorphoLayerTrace ↗](https://github.com/bayuat/modified-areselp)**<br>bayuat  ·  MATLAB | Modified ARESELP routines for annotating radar horizons. | [Tama (2025)](../papers/02-englacial-layers/2025-morpholayertrace.md) |
| **[IRHMapNet ↗](https://github.com/Ham-Moqadam/IRHMapNet)**<br>Ham-Moqadam | Trace internal reflecting horizons with a model and matched radargram patches. | [Moqadam (2025)](../papers/02-englacial-layers/2025-irhmapnet.md)<br>[IRHMapNet patches](https://zenodo.org/records/13985741) |

<a name="03-ice-bed"></a>

## Ice–bed interface mapping · 6

§III-C · Table V  /  [Papers (14)](../papers/03-ice-bed/README.md) ·  [Datasets (6)](../datasets/03-ice-bed/README.md) ·  [Code (6)](../code/03-ice-bed/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[IceAnatomy ↗](https://github.com/ki7077/IceAnatomy)**<br>ki7077  ·  Python | Dataset loading, baseline training and testing for surface and bed extraction. | [Dreier (2025)](../papers/03-ice-bed/2025-iceanatomy.md)<br>[IceAnatomy](https://zenodo.org/records/14036897) |
| **[Elevation inpainting ↗](https://github.com/Hecian/GEI_2022)**<br>Hecian  ·  Notebook | Generative elevation inpainting for Antarctic bed topography. The repository provides a notebook with limited setup notes. | [Cai (2023)](../papers/03-ice-bed/2023-elevation-inpainting.md) |
| **[STGM ↗](https://github.com/Heylylyl/STGM)**<br>Heylylyl  ·  PyTorch | Reconstruct Antarctic bed topography from sparse sounding observations. | [Cai (2025)](../papers/03-ice-bed/2025-stgm.md) |
| **[PickFormer ↗](https://github.com/vivian-ma97/PickFormer)**<br>vivian-ma97 · PyTorch | Frequency–spatial picking for airborne radar. The project lists AGAP, Totten, Pine Island and Antarctic Peninsula data and provides the model definition. | — |
| **[DomeC-BedElevation ↗](https://github.com/calvinshackleton/DomeC-BedElevation)**<br>calvinshackleton | Source scripts for the ensemble reconstruction of the ice–bed boundary near Dome C. | [Shackleton (2026)](../papers/03-ice-bed/2026-dome-c-ensemble.md)<br>[Dome C bed ensemble](https://doi.org/10.21334/NPOLAR.2026.D05BFE78)<br>[Dome C radar survey](https://doi.org/10.22663/KOPRI-KPDC-00003141) |
| **[ICIBS ↗](https://github.com/ki7077/ICIBS)**<br>ki7077 | Experiments with broader along-track context for boundary segmentation. See the preprint for split definitions. | [Dreier (2026)](../papers/03-ice-bed/2026-icibs.md) |

<a name="04-basal-environments"></a>

## Basal structures & materials · 3

§III-D · Table VI  /  [Papers (15)](../papers/04-basal-environments/README.md) ·  [Datasets (6)](../datasets/04-basal-environments/README.md) ·  [Code (3)](../code/04-basal-environments/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[ABC-Stacking ↗](https://github.com/vivian-ma97/ABC-Stacking-for-Subglacial-Lakes)**<br>vivian-ma97 | Ensemble prediction of subglacial lakes in the Gamburtsev Mountains, East Antarctica. | [Ma (2025)](../papers/04-basal-environments/2025-abc-stacking.md) |
| **[SSIGAN ↗](https://github.com/vivian-ma97/SSIGAN)**<br>vivian-ma97 | Anomaly scoring for basal wetness in the AGAP region. Check the authors’ use and redistribution notice before reuse. | [Ma (2026)](../papers/04-basal-environments/2026-ssigan.md) |
| **[EisVAE ↗](https://github.com/Dongsh/EisVAE)**<br>Dongsh  ·  Python | Cluster radar reflectance to identify lake candidates. The repository includes an AGAP-S example. | [Dong (2024)](../papers/04-basal-environments/2024-eisvae.md) |

<a name="05-shared-methods"></a>

## Shared methods & synthesis · 2

§II & §IV · Table VII  /  [Papers (21)](../papers/05-shared-methods/README.md) ·  [Datasets (2)](../datasets/05-shared-methods/README.md) ·  [Code (2)](../code/05-shared-methods/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[Open Polar Radar ↗](https://gitlab.com/openpolarradar/opr)**<br>Open Polar Radar  ·  GitLab | Polar radar processing tools and project documentation across survey types. | — |
| **[CReSIS Toolbox ↗](https://github.com/CReSIS/OLD_cresis-toolbox)**<br>CReSIS  ·  Legacy MATLAB | Legacy routines for calibrating, processing and displaying polar radar observations. | — |
