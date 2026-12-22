[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Denoising

# Noise Removal and Feature Extraction in Airborne Radar Sounding Data of Ice Sheets

**Xueyuan Tang, Sheng Dong, Kun Luo, Jingxue Guo, Lin Li, Bo Sun**

*Remote Sensing* · 2022 · Ref. 76 · 10.3390/rs14020399

[Publisher](https://doi.org/10.3390/rs14020399)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-50)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The airborne ice-penetrating radar (IPR) is an effective method used for ice sheet exploration and is widely applied for detecting the internal structures of ice sheets and for understanding the mechanism of ice flow and the characteristics of the bottom of ice sheets. However, because of the ambient influence and the limitations of the instruments, IPR data are frequently overlaid with noise and interference, which further impedes the extraction of layer features and the interpretation of the physical characteristics of the ice sheet. In this paper, we first applied conventional filtering methods to remove the feature noise and interference in IPR data. Furthermore, machine learning methods were introduced in IPR data processing for noise removal and feature extraction. Inspired by a comparison of the filtering methods and machine learning methods, we propose a fusion method combining both filtering methods and machine-learning-based methods to optimize the feature extraction in IPR data. Field data tests indicated that, under different conditions of IPR data, the application of different methods and strategies can improve the layer feature extraction.

## Conclusion

To enhance the feature presentations in IPR data, filtering methods are applied in the removal of feature noise and interference. In recent decades, machine-learning-based methods have improved the efficiency and accuracy of layer extraction from field radar data. We first compared the removal of fringe interference by F–K and KL filtering and second demonstrated the reduction in noise by the machine-learning-based DnCNN and K-SVD methods, as well as the extraction of bedrock interfaces by U-Net. The result suggests that the specific fringe interference can be effectively reduced using the filtering method and that machine-learning-based methods show good performance in layer extraction. Therefore, we proposed a fusion method based on filtering methods and machine learning. This fusion method provides an automatic approach in layer extraction with the advantages of both F–K of KL filtering in interference removal and the neural network in layer feature extraction. This method has potential applications to IPR data from the Antarctic and Greenland ice sheets as a constant strategy to rapidly extract features.

<!-- end of reading notes -->

## Citation

```text
Xueyuan Tang, Sheng Dong, Kun Luo, Jingxue Guo, Lin Li, Bo Sun (2022). Noise Removal and Feature Extraction in Airborne Radar Sounding Data of Ice Sheets. Remote Sensing. https://doi.org/10.3390/rs14020399
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
