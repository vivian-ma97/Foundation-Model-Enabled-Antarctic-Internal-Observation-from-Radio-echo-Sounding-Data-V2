# Foundation-Model-Enabled Antarctic Subglacial Observation from Radio-echo Sounding Data: A Review and Roadmap

Qian Ma · Li He · Wenhao Luo · Chen Lv · Tiantian Feng · Tong Hao

**[News](#news) · [Overview](#overview) · [Papers](papers/README.md) · [Datasets](datasets/README.md) · [Code](code/README.md) · [Radar profile](#profile) · [Citation](#citation) · [中文](guide/zh.md)**

[![Figure 1 from the review. Scientific motivation, airborne observations, interpretation challenges and the proposed Antarctic RES framework.](assets/foundation-model-roadmap.png)](assets/foundation-model-roadmap.png)

*Fig. 1. Scientific motivation and conceptual pathway for foundation-model-enabled Antarctic RES interpretation.* [Full resolution](assets/foundation-model-roadmap.png)

## News

- **2026-12-22**  Added [15 literature records](guide/updates.md), including two preprints and the study cited as Ref. 111. [Zotero / EndNote](catalog/december-2026.ris)
- **2026-12-22**  Added the [AGAP–GAMBIT profile](guide/gambit.md) and direct links to 10 datasets and 2 code repositories.
- **2026-08-05**  [Original collection](guide/records.md) with 70 reading records. Three [duplicate records](papers/alternate-records/README.md) are preserved separately.

## Overview

This repository accompanies our [review of Antarctic radio-echo sounding](guide/README.md). Section III follows the ice sheet from the snow surface to the subglacial environment. Sections IV–VI propose a research roadmap for Antarctic RES foundation models.

**[82 papers](papers/README.md) · [24 datasets](datasets/README.md) · [16 code projects](code/README.md) · [Citation index](catalog/papers.csv)**

| Observation target | Review | Papers | Datasets | Code |
|:--|:--|:--:|:--:|:--:|
| **[Surface & shallow firn](papers/01-surface-firn/README.md)** | §III-A · Table III | [16](papers/01-surface-firn/README.md) | [4](datasets/01-surface-firn/README.md) | [2](code/01-surface-firn/README.md) |
| **[Englacial layers & internal structures](papers/02-englacial-layers/README.md)** | §III-B · Table IV | [16](papers/02-englacial-layers/README.md) | [6](datasets/02-englacial-layers/README.md) | [3](code/02-englacial-layers/README.md) |
| **[Ice–bed interface mapping](papers/03-ice-bed/README.md)** | §III-C · Table V | [14](papers/03-ice-bed/README.md) | [6](datasets/03-ice-bed/README.md) | [6](code/03-ice-bed/README.md) |
| **[Basal structures & materials](papers/04-basal-environments/README.md)** | §III-D · Table VI | [15](papers/04-basal-environments/README.md) | [6](datasets/04-basal-environments/README.md) | [3](code/04-basal-environments/README.md) |
| **[Shared methods & synthesis](papers/05-shared-methods/README.md)** | §II & §IV · Table VII | [21](papers/05-shared-methods/README.md) | [2](datasets/05-shared-methods/README.md) | [2](code/05-shared-methods/README.md) |

## Selected studies

Each study name opens a reading note. **Paper**, **Data** and **Code** link directly to the publication and its documented resources. A missing link means we have not confirmed a corresponding release.


### III-A  Surface & shallow firn

[Papers (16)](papers/01-surface-firn/README.md) ·  [Datasets (4)](datasets/01-surface-firn/README.md) ·  [Code (2)](code/01-surface-firn/README.md)

| Study | Observation or task | Links |
|:--|:--|:--|
| **[SnACC DML](papers/01-surface-firn/2026-snacc-dml.md)** | Accumulation from five dated horizons | [Paper](https://doi.org/10.1029/2025gl118985) · [Data (profiles)](https://doi.pangaea.de/10.1594/PANGAEA.981128) · [Data (horizons)](https://doi.pangaea.de/10.1594/PANGAEA.983767) |
| **[Snow layer tracking](papers/01-surface-firn/2021-snow-accumulation.md)** | Greenland snow radar | [Paper](https://doi.org/10.3390/rs13142707) · [Code](https://github.com/BinaLab/ice-layer-tracking) |
| **[Wavelet residual network](papers/01-surface-firn/2026-crevasse-domain.md)** | Crevasses in McMurdo and Greenland | [Paper](https://radars.ac.cn/article/doi/10.12000/JR25237) |


### III-B  Englacial layers & internal structures

[Papers (16)](papers/02-englacial-layers/README.md) ·  [Datasets (6)](datasets/02-englacial-layers/README.md) ·  [Code (3)](code/02-englacial-layers/README.md)

| Study | Observation or task | Links |
|:--|:--|:--|
| **[EDML chronology](papers/02-englacial-layers/2025-edml-chronology.md)** | Dating nine internal reflectors | [Paper](https://doi.org/10.5194/tc-19-1153-2025) · [Data](https://doi.pangaea.de/10.1594/PANGAEA.973266) |
| **[IRHMapNet](papers/02-englacial-layers/2025-irhmapnet.md)** | Tracing internal reflecting horizons | [Paper](https://doi.org/10.1029/2024jh000493) · [Data](https://zenodo.org/records/13985741) · [Code](https://github.com/Ham-Moqadam/IRHMapNet) |
| **[MorphoLayerTrace](papers/02-englacial-layers/2025-morpholayertrace.md)** | Semi-automatic layer annotation | [Paper](https://doi.org/10.1145/3672608.3707935) · [Code](https://github.com/bayuat/modified-areselp) |
| **[Repeat surveys](papers/02-englacial-layers/2026-repeat-lines.md)** | Change detection on 2014 and 2016 profiles | [Paper](https://doi.org/10.1117/12.3117033) |


### III-C  Ice–bed interface mapping

[Papers (14)](papers/03-ice-bed/README.md) ·  [Datasets (6)](datasets/03-ice-bed/README.md) ·  [Code (6)](code/03-ice-bed/README.md)

| Study | Observation or task | Links |
|:--|:--|:--|
| **[IceAnatomy](papers/03-ice-bed/2025-iceanatomy.md)** | Surface and bed segmentation | [Paper](https://doi.org/10.5194/tc-19-5337-2025) · [Data](https://zenodo.org/records/14036897) · [Code](https://github.com/ki7077/IceAnatomy) |
| **[Dome C](papers/03-ice-bed/2026-dome-c-ensemble.md)** | Bed elevation and thickness ensembles | [Paper](https://doi.org/10.5194/tc-20-6477-2026) · [Data (grids)](https://doi.org/10.21334/NPOLAR.2026.D05BFE78) · [Data (flights)](https://doi.org/10.22663/KOPRI-KPDC-00003141) · [Code](https://github.com/calvinshackleton/DomeC-BedElevation) |
| **[STGM](papers/03-ice-bed/2025-stgm.md)** | Bed topography from sparse observations | [Paper](https://doi.org/10.1016/j.cageo.2025.105857) · [Code](https://github.com/Heylylyl/STGM) |
| **[ICIBS (preprint)](papers/03-ice-bed/2026-icibs.md)** | Along-track context for ice boundaries | [Preprint](https://arxiv.org/abs/2610.27912) · [Code](https://github.com/ki7077/ICIBS) |
| **PickFormer** | Frequency–spatial ice–bed picking | [Code](https://github.com/vivian-ma97/PickFormer) |


### III-D  Basal structures & materials

[Papers (15)](papers/04-basal-environments/README.md) ·  [Datasets (6)](datasets/04-basal-environments/README.md) ·  [Code (3)](code/04-basal-environments/README.md)

| Study | Observation or task | Links |
|:--|:--|:--|
| **[ABC-Stacking](papers/04-basal-environments/2025-abc-stacking.md)** | Lake detection in the Gamburtsev Mountains | [Paper](https://doi.org/10.1109/tgrs.2025.3587133) · [Code](https://github.com/vivian-ma97/ABC-Stacking-for-Subglacial-Lakes) |
| **[SSIGAN](papers/04-basal-environments/2026-ssigan.md)** | Basal wetness in East Antarctica | [Paper](https://doi.org/10.1098/rsta.2025.0088) · [Code](https://github.com/vivian-ma97/SSIGAN) |
| **[Radar film](papers/04-basal-environments/2026-lake-floor-radiometry.md)** | Secondary reflections from lake floors | [Paper](https://doi.org/10.1017/jog.2026.10212) · [Data](https://www.radarfilm.studio/) |
| **[COLDEX](papers/04-basal-environments/2026-dome-a-basal-units.md)** | Basal ice units south of Dome A | [Paper](https://doi.org/10.5194/tc-20-453-2026) · [Data (thickness)](https://doi.org/10.15784/601912) · [Data (scattering)](https://doi.org/10.15784/601972) |


### II & IV  Shared methods & synthesis

[Papers (21)](papers/05-shared-methods/README.md) ·  [Datasets (2)](datasets/05-shared-methods/README.md) ·  [Code (2)](code/05-shared-methods/README.md)

| Study | Observation or task | Links |
|:--|:--|:--|
| **[CyCoRS](papers/05-shared-methods/2025-cycors.md)** | Self-supervised features for two tasks | [Paper](https://doi.org/10.1117/12.3069579) |
| **[Few-shot learning](papers/05-shared-methods/2025-spatial-few-shot.md)** | Pixel classification across MCoRDS surveys | [Paper](https://doi.org/10.1109/tgrs.2025.3546160) |


## Profile

**AGAP–GAMBIT  /  East Antarctica  /  9 January 2009  /  MCRDS 20090109_04_019**

[![Airborne radar echoes, with file-supplied surface and bed picks plotted against two-way travel time.](assets/gambit-019-picks.png)](guide/gambit.md)

The surface return (blue) stays near 2 µs. The bed return (red) arrives about 20 µs later at 6 km than at 29 km. These picks come from the radar file. [Survey](https://pgg.ldeo.columbia.edu/data/agap-gambit) · [Profile notes](guide/gambit.md) · [Plotting code](tools/plot_profile.py)

## Getting started

Use the links above to browse on GitHub. For offline search, download the repository and open [index.html](index.html) in a browser. You can select a chapter, search by author or reference number, switch between English and Chinese, and move along the measured profile.

[Update the collection](tools/README.md) · [Metadata](catalog/library.json) · [Back to overview](#overview)

## Citation

For individual papers, data and software, cite the original sources linked above. The companion review is currently listed by its manuscript title.

> Qian Ma, Li He, Wenhao Luo, Chen Lv, Tiantian Feng and Tong Hao. *Foundation-Model-Enabled Antarctic Subglacial Observation from Radio-echo Sounding Data: A Review and Roadmap*. Manuscript.
