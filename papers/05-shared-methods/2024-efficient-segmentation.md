[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Segmentation

# Efficient semantic segmentation of radar sounder data

**Milkisa Tesfaye Yebasse, Lorenzo Bruzzone**

*Artificial Intelligence and Image and Signal Processing for Remote Sensing XXX* · 2024 · Further reading · 10.1117/12.3031783

[Publisher](https://doi.org/10.1117/12.3031783)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-34)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar sounders are active sensors that operate by transmitting electromagnetic waves toward the subsurface of a target area and capturing the reflected signals. The reflected signals are then processed to create images or maps of the target subsurface. Supervised deep learning techniques have emerged as powerful tools for radar sounder data analysis. However, they require a significant amount of labeled data, which is challenging given both the difficulty of acquiring such data in specific subsurface environments and the cost of labeling them with complex photointerpretation procedures. Recently, some methods have been proposed to segment the radargrams by employing deep complex models or pretrained networks. However, these methods may lead to models that are too complex for the problem and computationally inefficient. Thus, we present a computationally efficient u2net model that combines u2net and octave convolution. This combination offers the advantage of a deep efficient architecture with rich multi-scale features while keeps computational and memory requirements relatively low. The results show the efficiency and adaptability of our model to the availability of limited labeled data and its generalization capabilities when augmented with additional data. Furthermore, our proposed model significantly reduces the number of parameters used compared to existing methods for radar sounder segmentation.

## Conclusion

In this paper, we have addressed the problem of developing an efficient deep learning architecture capable of handling limited data. We have proposed efficient u2net which is based on u2net and octave convolution.U2net architecture is nested u-structure with multi-level deep feature extraction. It is constructed using RSU blocks, allowing the network to capture local and global information at various distances. Additionally, octave convolution enhances the model efficiency by eliminating spatially redundant data. Notably, our model is trained from scratch and thus does not rely on pretrained backbones. Thus, it offers flexibility and adaptability for analyzing data acquired in diverse scenarios. The method was tested using the MCoRDS dataset, which contains radagrams sorted into three classes: 1) Ice layer, 2) Noise, and 3) Bedrock. Our experiments demonstrate that Efficient U2Net achieves high accuracy in segmenting subsurfaces on the MCoRDS-1 dataset, both with and without data augmentation, while maintaining the lowest computational complexity. The model handles limited radar sounder data effectively and shows good generalization capability when augmented with additional data. In future research, we aim to apply our method to radargrams acquired on different planets and with different instruments that have varying radiometric properties.

<!-- end of reading notes -->

## Citation

```text
Milkisa Tesfaye Yebasse, Lorenzo Bruzzone (2024). Efficient semantic segmentation of radar sounder data. Artificial Intelligence and Image and Signal Processing for Remote Sensing XXX. https://doi.org/10.1117/12.3031783
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
