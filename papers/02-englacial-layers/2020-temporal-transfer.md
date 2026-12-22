[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Transfer learning

# Multi-Scale and Temporal Transfer Learning for Automatic Tracking of Internal Ice Layers

**Masoud Yari, Maryam Rahnemoonfar, John Paden**

*IGARSS 2020 - 2020 IEEE International Geoscience and Remote Sensing Symposium* · 2020 · Ref. 87 · 10.1109/igarss39084.2020.9323758

[Publisher](https://doi.org/10.1109/igarss39084.2020.9323758)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-48)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Pragmatic Deep Learning techniques in recent years have greatly influenced our approaches to data analysis. However, in many real-world problems, even when a large dataset is available, Deep Learning methods have shown less success, for the lack of large labeled dataset, presence of noise, or missing data. In this work, our goal is to track internal ice layers in radar images gathered with various sensors in different years. We will show that transfer learning will not generally work well. However, if the Deep Learning model gets trained on noisy images, there would be a significant improvement. Unlike spatial Transfer Learning, our experiments show that temporal Transfer Learning can provide considerably better results.

## Conclusion

There are two main obstacles in applying deep learning methods on complex data, such as radar data. The first and most important obstacle is the lack of labeled data. In our case, we have a semi-automated system to generate labeled data; however, it can generate a limited amount of labeled data, and will not work well when the image is too noisy. The second obstacle is the high frequency of noise in our images. In this case, transfer learning works very poorly. Normally, deep learning models get trained on optical images with low background noise; therefore, they are unstable in the presence of too much noise.

To address the first issue, we used a multi-scale deep learning architecture. That is a more robust approach, as shown in our experiments. To deal with the second issue, we trained the model on the largest available dataset in one year only. We showed that a transfer learning technique works quite well for other years.

<!-- end of reading notes -->

## Citation

```text
Masoud Yari, Maryam Rahnemoonfar, John Paden (2020). Multi-Scale and Temporal Transfer Learning for Automatic Tracking of Internal Ice Layers. IGARSS 2020 - 2020 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss39084.2020.9323758
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
