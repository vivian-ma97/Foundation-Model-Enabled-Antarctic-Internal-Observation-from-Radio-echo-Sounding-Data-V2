[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Review

# Harnessing machine learning to improve ice sheet bed mapping

**Steven Palmer, Charlie Kirkwood**

*Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences* · 2026 · Ref. 95 · 10.1098/rsta.2024.0539

[Publisher](https://doi.org/10.1098/rsta.2024.0539)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-39)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Airborne radio-echo sounding (RES) surveys are currently the primary method of measuring ice sheet thickness to derive subglacial topography, which underpins modelling efforts to improve projections of sea-level rise. However, the scientific impact of these campaigns is hampered by the time required to process the resulting radargrams. Here, we provide an overview of recent advances in machine learning (ML) relevant to ice sheet RES research to show that ML can enhance the value of RES data collected during past campaigns. We highlight two key areas where ML is already being used to enhance RES data analysis: (i) denoising and automated picking of radar returns; (ii) improved spatial interpolation and uncertainty quantification of flightline data. In addition, we suggest two areas where ML may also have a role when planning future surveys. We present examples from Antarctic and Greenland Ice Sheets that demonstrate how ML-driven approaches can outperform traditional methods for interpolation of basal topography and show that advances have been made in ML-based automated extraction of reflecting horizons from radargrams. As numerical ice sheet models become increasingly sophisticated, integrating ML throughout the workflow may help maximize observational value and guide future strategic efforts in the Polar Regions.

This article is part of the Theo Murphy meeting issue ‘Next generation ice-sheet bed measurements’.

## Conclusion

We have summarized recent efforts to integrate ML into the analysis of data collected during airborne RES campaigns. Examples from published literature show that ML methods can enhance core components of RES survey analysis, including (i) improving bed-picking through ML-based denoising and automated layer detection (e.g. [16]) and (ii) interpolating bed topography with spatially explicit uncertainty estimates (e.g. [45]). We also discuss some potential uses of ML in the planning phase of future RES surveys, specifically, target prioritization and optimizing flight planning under operational constraints via RL.

The integration of ML into RES survey workflows offers to enhance the ability of glaciologists to map and understand inaccessible subglacial environments. These developments will contribute to improved definition of boundaries and initial conditions in ice sheet models, helping to achieve the goal of reducing uncertainty in the rates of ice sheet contributions to sea level.

We suggest that generalization across ice sheets should be explored—approaches trained in Greenland must be evaluated and potentially adapted for Antarctic conditions, accounting for different ice dynamics, radar systems and surface characteristics. Radar signal processing would benefit from larger-scale experiments with transfer learning and self-supervised learning, particularly in regions of sparse or noisy data [51].

We fully endorse the current community initiatives like RINGS and suggest that shared benchmark datasets, open-source implementations and standardized evaluation metrics will become increasingly important. An openly accessible platform for comparing methods on common tasks such as bed interpolation, IRH tracing and flight planning would facilitate coordination of efforts and accelerate progress.

<!-- end of reading notes -->

## Citation

```text
Steven Palmer, Charlie Kirkwood (2026). Harnessing machine learning to improve ice sheet bed mapping. Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences. https://doi.org/10.1098/rsta.2024.0539
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
