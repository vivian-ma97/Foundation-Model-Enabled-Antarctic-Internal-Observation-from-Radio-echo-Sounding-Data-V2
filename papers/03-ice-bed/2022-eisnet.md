[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Joint mapping

# EisNet: Extracting Bedrock and Internal Layers From Radiostratigraphy of Ice Sheets With Machine Learning

**Sheng Dong, Xueyuan Tang, Jingxue Guo, Lei Fu, Xiaofei Chen, Bo Sun**

*IEEE Transactions on Geoscience and Remote Sensing* · 2022 · Ref. 98 · 10.1109/tgrs.2021.3136648

[Publisher](https://doi.org/10.1109/tgrs.2021.3136648)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-35)

Also relevant to [Englacial layers & internal structures](../../papers/02-englacial-layers/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The ice–bedrock interfaces at the bottoms of ice sheets and the internal ice layers record the historical evolution of the ice sheets and are important indicators for inferring glacier dynamics and explaining subglacial topographies. Radardetected bedrock and internal ice layers can be used to observe conditions in the interiors and bottoms of ice sheets. The low contrast of the internal layers’ feature in radar images, as well as the effects of ice flow, makes it challenging to automatically extract and trace the layers and interfaces of ice sheets. Manual or semiautomatic methods are extensively applied in bedrock and internal ice layers’ extractions. However, the conventional methods require large amounts of time. Especially when processing a large number of radar observation data, the accuracy and efficiency of conventional methods are untoward. Therefore, we propose EisNet, a fusion system consisting of deep neural networks, to extract the multiple types of internal layers. Because of the rareness of high-precision extraction of ice layers, it is virtually impossible to train EisNet in observational data with the corresponded label of ice layers. To train EisNet, we design a novel synthetic method for radar images based on artifact noise and characteristic textures that are similar to those in the observation data. The validation in synthetic data proves EisNet’s capacity for layer extraction and noise removal. The field data application shows the generalization and adaptation abilities of EisNet and indicates that EisNet can significantly improve the efficiency of the automatic processing of ice sheet radiostratigraphy.

## Conclusion

For a long time, glacier research has been impeded by the low efficiency and high mismatch of the extraction of internal layers and bedrock interfaces from radiostratigraphy. EisNet provides an efficient and constant extraction solution for isochronic layer and ice–bedrock interface from radiostratigraphy. The EisNet includes a convolutional discriminator for the classification of input radar image slices, a CED-II extractor for internal layer extraction, and a CED-IR extractor for extraction of both internal layer and bedrock interface. To train each subnetwork in EisNet, a synthetic method is proposed to generate sufficient radar image datasets. After training, EisNet is validated on synthetic data and field data. The results suggest that EisNet greatly improves efficiency and provides a unified strategy for extracting internal layers and bedrock interfaces. Moreover, the application in large-scale field data demonstrates the uniformity and continuity of layer extraction.

<!-- end of reading notes -->

## Citation

```text
Sheng Dong, Xueyuan Tang, Jingxue Guo, Lei Fu, Xiaofei Chen, Bo Sun (2022). EisNet: Extracting Bedrock and Internal Layers From Radiostratigraphy of Ice Sheets With Machine Learning. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2021.3136648
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
