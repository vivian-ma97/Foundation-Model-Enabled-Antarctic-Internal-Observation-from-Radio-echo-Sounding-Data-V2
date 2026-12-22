[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Firn thickness

# CannySegNet: Canny-Guided Deep Learning for Firn Layer Extraction and Thickness Estimation in Airborne Snow Radar Echograms

**Hanqiang Zhou, Yang Zhou, Xiaofei Hu, Jiali Tian**

*IEEE Transactions on Geoscience and Remote Sensing* · 2026 · Ref. 12 · 10.1109/tgrs.2026.3709221

[Publisher](https://doi.org/10.1109/tgrs.2026.3709221)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-26)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The firn layer serves as a key proxy for understanding the near-surface structure, dynamic processes, and evolutionary history of snow and ice. However, existing methods often treat the firn layer as a single “line” during extraction. Moreover, due to the inherently low SNR of snow radar images and the ambiguity of layer boundaries, the extraction accuracy remains limited. To enhance the precision of layer extraction, this study proposes an automatic firn layer extraction and thickness estimation framework based on semantic segmentation. The core algorithm, CannySegNet, refines boundary details in feature space through a feature fusion module and incorporates structural priors for weight guidance, thereby directing the model’s focus to the correct layers and significantly improving the capability of extracting layer boundaries. The results show gains of 2.35% in mIoU, 0.95% in precision, and 1.86% in F1-score, while the mean absolute error (MAE) is reduced by 0.04. In the test of nearly a hundred consecutive radar echo images, the consistency rate reached 85.63%. The complete pipeline further incorporates data augmentation, dual-model cooperative inference, and Canny-edge-guided refinement. When applied to multiyear radar data, the method reveals systematic spatial variations in firn layer thickness: thicker layers concentrate along the Antarctic margin and thin progressively toward the interior. In addition, layer thickness is inversely correlated with surface slope, bed elevation, and surface elevation.

## Conclusion

Firn layers are shaped by surface mass balance, surface elevation, basal topography, and other factors, so their extraction and thickness assessment provide a vital basis for understanding ice-sheet change and dynamic evolution. In this study, we present a semantic-segmentation approach that couples CannySegNet with a purpose-built processing pipeline. CannySegNet refines boundary delineation via a feature-fusion module and structural priors, lifting eciency far beyond manual methods while outperforming mainstream networks by 2.23% mIoU, 0.95% precision, and 1.86% F1 and reducing MAE by 0.04. In addition, in the test of nearly a hundred consecutive and full radar images, the consistency rate achieved an outstanding performance of 85.63%. The complete workflow adds data augmentation, dual-model cooperative inference, and Cannyguided refinement, and scales to multiyear datasets to deliver a systematic characterization of the spatiotemporal distribution of internal-layer thickness across Antarctica. Future work will address the ineciency and subjectivity in dataset construction by exploring numerical simulation-based modeling approaches to generate synthetic datasets with controllable physical parameters [52], [53], [56]. Building on this, domain adaptation research will be conducted to enhance the model’s generalization capability and physical plausibility in real and complex scenarios.

<!-- end of reading notes -->

## Citation

```text
Hanqiang Zhou, Yang Zhou, Xiaofei Hu, Jiali Tian (2026). CannySegNet: Canny-Guided Deep Learning for Firn Layer Extraction and Thickness Estimation in Airborne Snow Radar Echograms. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2026.3709221
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
