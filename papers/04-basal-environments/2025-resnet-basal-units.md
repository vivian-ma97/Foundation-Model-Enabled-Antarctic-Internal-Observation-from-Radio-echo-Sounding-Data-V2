[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Basal units

# Automatic Identification of Basal Units in Ice Sheets Based on ResNet and Weight Control

**Shinan Lang, Changli Liu, Xiangbin Cui, Lin Li, Bo Sun, Martin Siegert**

*IEEE Transactions on Geoscience and Remote Sensing* · 2025 · Ref. 110 · 10.1109/tgrs.2025.3543487

[Publisher](https://doi.org/10.1109/tgrs.2025.3543487)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-23)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

In recent decades, radio-echo sounding (RES) has been extensively applied to study the flow and form of polar ice sheets. In certain regions within the ice sheet, the RES reveals a structure referred to as a “basal unit,” which differs from the overlying ice in terms of its characteristics, structure, and origin, and plays a significant role in the ice’s rheology and flow dynamics. However, methods for detecting basal units in RES data are semiquantitative and can lead to inconsistent identification. To address this issue, we propose an automatic “basal unit identification method” based on residual network (ResNet) and weight control. The method improves upon previous works in three aspects: 1) it simultaneously uses the signal and image features of RES and reduces inaccuracies associated with image analysis; 2) this method assigns weight to signal features that are affected by backscatter consistent with high particle concentrations in basal units, reduces the interference of concentration on signal characteristics, and improves the ability to identify basal unit; and 3) it provides weights related to signal feature recognition and calculates a composite recognition result that automatically identifies basal units. To validate the method’s effectiveness, we applied it to airborne RES data collected in recent years from the Gamburtsev Subglacial Mountains (GSMs) and Princess Elizabeth Land (PEL) regions in East Antarctica. A comparative analysis of the new method and previous methods indicates more accurate basal unit identification due to stronger resistance to interference from backscatter consistent with high particle concentrations.

## Conclusion

We offer an improved automatic basal unit identification method that simultaneously uses both signal and image features from RES data. The method separately assigns weights to the RES image and signal feature and computes a combined identification result to address the issue of inaccurate basal unit identification caused by backscatter consistent with high particle concentrations. Our method, which is based on ResNet and weight control, involves selecting 10 738 segmented datasets to train and test the model. Analysis of results indicates that the method achieved higher basal unit identification accuracy than existing methods, identified with precision more basal units across a variety of areas, and demonstrated greater resilience to interference from backscatter consistent with high particle concentrations. In future developments, we will apply the method to different datasets and regions to evaluate the robustness and practical applicability of the new approach and to decipher the occurrence and distribution of basal units across the Antarctic continent.

<!-- end of reading notes -->

## Citation

```text
Shinan Lang, Changli Liu, Xiangbin Cui, Lin Li, Bo Sun, Martin Siegert (2025). Automatic Identification of Basal Units in Ice Sheets Based on ResNet and Weight Control. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2025.3543487
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
