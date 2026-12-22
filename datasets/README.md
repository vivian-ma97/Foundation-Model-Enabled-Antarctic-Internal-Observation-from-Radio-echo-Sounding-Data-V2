[Home](../README.md)  /  [News](../guide/updates.md)  /  [Papers](../papers/README.md)  /  **Datasets**  /  [Code](../code/README.md)  /  [Review guide](../guide/README.md)

# Datasets

Open an archive or data record via the resource name. The collection includes observations, annotations, inventories and derived maps. Check the location, survey, version, licence and processing level before use.

A linked paper identifies a documented relationship. A dash indicates a stand-alone resource.

<a name="01-surface-firn"></a>

## Surface & shallow firn · 4

§III-A · Table III  /  [Papers (16)](../papers/01-surface-firn/README.md) ·  [Datasets (4)](../datasets/01-surface-firn/README.md) ·  [Code (2)](../code/01-surface-firn/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[Snow radar profiles ↗](https://nsidc.org/data/irsno1b/versions/2)**<br>NSIDC  ·  IRSNO1B v2 | Geolocated snow radar echoes from Operation IceBridge. Select Antarctic survey flights before comparing campaigns. | — |
| **[Snow Radar Echogram Dataset ↗](https://gitlab.com/openpolarradar/opr/-/wikis/Machine-Learning-Guide)**<br>Open Polar Radar  ·  SRED | Annotated Greenland snow echograms for layer tracing and transfer studies. Follow the data guide for access. | — |
| **[SnACC DML radar lines ↗](https://doi.pangaea.de/10.1594/PANGAEA.981128)**<br>AWI · PANGAEA | Airborne ultra-wideband profiles from the 2023/24 survey on the western Dronning Maud Land plateau. | [Zuhr (2026)](../papers/01-surface-firn/2026-snacc-dml.md)<br>[SnACC DML horizons](https://doi.pangaea.de/10.1594/PANGAEA.983767) |
| **[SnACC DML horizons ↗](https://doi.pangaea.de/10.1594/PANGAEA.983767)**<br>AWI · PANGAEA | Travel times for five dated horizons and the associated surface mass balance estimates. | [Zuhr (2026)](../papers/01-surface-firn/2026-snacc-dml.md)<br>[SnACC DML radar lines](https://doi.pangaea.de/10.1594/PANGAEA.981128) |

<a name="02-englacial-layers"></a>

## Englacial layers & internal structures · 6

§III-B · Table IV  /  [Papers (16)](../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../datasets/02-englacial-layers/README.md) ·  [Code (3)](../code/02-englacial-layers/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[Dome A to South Pole ↗](https://data.bas.ac.uk/full-record.php?id=GB%2FNERC%2FBAS%2FPDC%2F01809)**<br>British Antarctic Survey  ·  East Antarctica | Three dated internal reflecting horizons traced with PASIN and PASIN2. | — |
| **[Pine Island Glacier ↗](https://data.bas.ac.uk/full-record.php?id=GB%2FNERC%2FBAS%2FPDC%2F01459)**<br>British Antarctic Survey  ·  West Antarctica | Four dated internal horizons in the glacier catchment, with ages tied to the WAIS Divide chronology. | — |
| **[IRHMapNet patches ↗](https://zenodo.org/records/13985741)**<br>Zenodo  ·  Radargrams and masks | Paired radargram patches and binary masks for tracing internal horizons. | [Moqadam (2025)](../papers/02-englacial-layers/2025-irhmapnet.md)<br>[IRHMapNet](https://github.com/Ham-Moqadam/IRHMapNet) |
| **[EDML horizon chronology ↗](https://doi.pangaea.de/10.1594/PANGAEA.973266)**<br>AWI · PANGAEA | Horizon positions, ages and uncertainties across western Dronning Maud Land. | [Franke (2025)](../papers/02-englacial-layers/2025-edml-chronology.md) |
| **[Wilkes Basin isochrones ↗](https://doi.org/10.5281/zenodo.17348093)**<br>Zenodo | Nine internal horizons used to constrain ice-sheet simulations. | [Bodart (2026)](../papers/02-englacial-layers/2026-isochrone-constraints.md)<br>[Dronning Maud Land isochrones](https://doi.org/10.5281/zenodo.17348975) |
| **[Dronning Maud Land isochrones ↗](https://doi.org/10.5281/zenodo.17348975)**<br>Zenodo | Seven horizons used for comparison with ice-sheet model output. | [Bodart (2026)](../papers/02-englacial-layers/2026-isochrone-constraints.md)<br>[Wilkes Basin isochrones](https://doi.org/10.5281/zenodo.17348093) |

<a name="03-ice-bed"></a>

## Ice–bed interface mapping · 6

§III-C · Table V  /  [Papers (14)](../papers/03-ice-bed/README.md) ·  [Datasets (6)](../datasets/03-ice-bed/README.md) ·  [Code (6)](../code/03-ice-bed/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[IceAnatomy ↗](https://zenodo.org/records/14036897)**<br>Zenodo  ·  Multi-region benchmark | Radargrams, reference surface and bed picks, and benchmark splits for boundary extraction. | [Dreier (2025)](../papers/03-ice-bed/2025-iceanatomy.md)<br>[IceAnatomy](https://github.com/ki7077/IceAnatomy) |
| **[MCoRDS ice thickness ↗](https://nsidc.org/data/irmcr2/versions/1)**<br>NSIDC  ·  IRMCR2 v1 | Along-track ice thickness and the locations of the surface and bottom returns. | — |
| **[Bedmap3 ↗](https://data.bas.ac.uk/full-record.php?id=GB%2FNERC%2FBAS%2FPDC%2F01615)**<br>British Antarctic Survey  ·  Antarctica | Gridded ice thickness, bed elevation and surface elevation. Check source surveys before independent testing. | — |
| **[BedMachine Antarctica ↗](https://nsidc.org/data/nsidc-0756/versions/4)**<br>NSIDC  ·  Version 4 | Gridded bed geometry and ice thickness for regional context. Compare provenance with test lines. | — |
| **[Dome C bed ensemble ↗](https://doi.org/10.21334/NPOLAR.2026.D05BFE78)**<br>Norwegian Polar Institute | Grids of bed elevation and ice thickness with alternative realizations. | [Shackleton (2026)](../papers/03-ice-bed/2026-dome-c-ensemble.md)<br>[Dome C radar survey](https://doi.org/10.22663/KOPRI-KPDC-00003141)<br>[DomeC-BedElevation](https://github.com/calvinshackleton/DomeC-BedElevation) |
| **[Dome C radar survey ↗](https://doi.org/10.22663/KOPRI-KPDC-00003141)**<br>KOPRI · University of Alabama | Flight-line radar observations used in the multi-campaign compilation. | [Shackleton (2026)](../papers/03-ice-bed/2026-dome-c-ensemble.md)<br>[Dome C bed ensemble](https://doi.org/10.21334/NPOLAR.2026.D05BFE78)<br>[DomeC-BedElevation](https://github.com/calvinshackleton/DomeC-BedElevation) |

<a name="04-basal-environments"></a>

## Basal structures & materials · 6

§III-D · Table VI  /  [Papers (15)](../papers/04-basal-environments/README.md) ·  [Datasets (6)](../datasets/04-basal-environments/README.md) ·  [Code (3)](../code/04-basal-environments/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[Active subglacial lake inventory ↗](https://nsidc.org/data/nsidc-0523/versions/1)**<br>NSIDC  ·  ICESat altimetry | Lake boundaries and volume changes inferred from surface elevation changes. These are indirect observations. | — |
| **[Gamburtsev Province radar survey ↗](https://data.bas.ac.uk/full-record.php?id=GB%2FNERC%2FBAS%2FPDC%2F01311)**<br>British Antarctic Survey  ·  AGAP | Airborne sounding from East Antarctica, 2007–2009. Radar profiles provide evidence for basal interpretation. | — |
| **[Global subglacial lake inventory ↗](https://doi.org/10.15131/shef.data.18094037.v1)**<br>University of Sheffield  ·  Global | A compiled lake database with separate regional tables. Use the Antarctica subset for regional comparisons. | — |
| **[Radar Film Archive ↗](https://www.radarfilm.studio/)**<br>SPRI–TUD–NSF | Digitized airborne radar film for examining lake surface and lake floor reflections. | [Conger (2026)](../papers/04-basal-environments/2026-lake-floor-radiometry.md) |
| **[Dome A basal units ↗](https://doi.org/10.15784/601912)**<br>USAP-DC · COLDEX | Interpreted thickness of basal units along East Antarctic radar profiles. | [Yan (2026)](../papers/04-basal-environments/2026-dome-a-basal-units.md)<br>[Dome A scattering fraction](https://doi.org/10.15784/601972) |
| **[Dome A scattering fraction ↗](https://doi.org/10.15784/601972)**<br>USAP-DC · COLDEX | Fraction of the basal unit thickness exhibiting incoherent scattering in COLDEX profiles. | [Yan (2026)](../papers/04-basal-environments/2026-dome-a-basal-units.md)<br>[Dome A basal units](https://doi.org/10.15784/601912) |

<a name="05-shared-methods"></a>

## Shared methods & synthesis · 2

§II & §IV · Table VII  /  [Papers (21)](../papers/05-shared-methods/README.md) ·  [Datasets (2)](../datasets/05-shared-methods/README.md) ·  [Code (2)](../code/05-shared-methods/README.md)

| Resource | Coverage and use | Linked paper |
|:--|:--|:--|
| **[MCoRDS depth sounder profiles ↗](https://nsidc.org/data/irmcr1b/versions/2)**<br>NSIDC  ·  IRMCR1B v2 | Geolocated airborne echo strength profiles. Select the survey and processing level before training. | — |
| **[Open Polar Radar archive ↗](https://data.cresis.ku.edu/)**<br>CReSIS  ·  Multiple instruments | Radar depth sounder, snow and accumulation archives. See the host’s current access instructions. | — |
