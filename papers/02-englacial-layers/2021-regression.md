[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer thickness

# Regression Networks for Calculating Englacial Layer Thickness

**Debvrat Varshney, Maryam Rahnemoonfar, Masoud Yari, John Paden**

*2021 IEEE International Geoscience and Remote Sensing Symposium IGARSS* · 2021 · Ref. 94 · 10.1109/igarss47720.2021.9553596

[Publisher](https://doi.org/10.1109/igarss47720.2021.9553596)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-53)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Ice thickness estimation is an important aspect of ice sheet modelling. In this work, we use convolutional neural networks (CNN) with multiple output nodes to regress and learn the thickness of internal ice layers in Snow Radar images captured over northwest Greenland. We experiment with some state-of-the-art CNNs to obtain a mean absolute error of 1.251 pixels of thickness estimation over the test set. Such regression-based networks can further be improved by embedding domain knowledge and radar information in the neural network in order to reduce the requirement of manual annotations.

## Conclusion

This work saw the successful use of CNNs in regressing ice layer thickness values, which is an important requirement for climate studies. Further, the skip or dense connections from ResNet and DenseNet were found to be more useful than depthwise convolutions or the inception module. Directly regressing for layer thickness values is much more useful than performing semantic segmentation and calculating thickness as a post-processing step. For future work, such regression networks can be combined with domain knowledge in order to retrieve accurate information with lesser number of labels.

<!-- end of reading notes -->

## Citation

```text
Debvrat Varshney, Maryam Rahnemoonfar, Masoud Yari, John Paden (2021). Regression Networks for Calculating Englacial Layer Thickness. 2021 IEEE International Geoscience and Remote Sensing Symposium IGARSS. https://doi.org/10.1109/igarss47720.2021.9553596
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
