[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Transformers

# EchoViT: Vision Transformers Using Fast-And-Slow Time Embeddings

**Oluwanisola Ibikunle, Debvrat Varshney, Jilu Li, Maryam Rahnemoonfar, John Paden**

*IGARSS 2023 - 2023 IEEE International Geoscience and Remote Sensing Symposium* · 2023 · Ref. 72 · 10.1109/igarss52108.2023.10281822

[Publisher](https://doi.org/10.1109/igarss52108.2023.10281822)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-33)

Also relevant to [Shared methods & synthesis](../../papers/05-shared-methods/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

This paper details the preliminary efforts of applying the deep learning transformer architecture to automatically track annual layer stratigraphy in echogram images obtained from mapping near-surface ice layers using airborne radars. Following the success of the transformer architecture in the natural language processing and computer vision communities, we explore a variant termed Echogram Vision Transformer (EchoViT) on the radar echogram layer tracking (RELT) problem. The proposed approach divides the echogram images into patches using different schemes inspired by tokenization methods in natural language processing. We then apply a soft-attention mechanism to model interdependencies between the patches, capturing spatiotemporal stratigraphic information. Experiments conducted on the CREED dataset demonstrate the superiority of transformer-based architectures over existing convolutional-based architectures. Furthermore, the EchoViT fast-time and EchoViT slow-time patchifying schemes achieved precise tracking of the layers with submeter MAE of 3.39 and 3.55, respectively, while the use of cropped patches led to suboptimal results.

## Conclusion

The EchoViT (Echogram Vision Transformer) model takes its inspiration from the classic ViT designed to investigate different “patchifying” schemes for remotely-sensed echogram images. To generate the desired dense pixel-wise classification output, we designed a simple fully convolutional prediction module to process the output of the encoder. Our experiments reveal that fast-time and slow-time patching schemes correctly model the input-output relationship of the echograms and the internal layers by correctly tracking the snow accumulation layers in the echograms. More so, the EchoViT establishes a new state-of-the-art performance of 3.3 overall mean absolute error (MAE) on the L1 test segment of the CREED dataset which is equivalent to a sterling submeter (∼ 14cm) tracking error. This surpasses the previous benchmarks by top convolutional-based models such as UNet and FCN. This demonstrates the viability of Transformer architectures to solve the radar echogram layer tracking (RELT) problem prompting the need to explore transformer-based semi-supervised and unsupervised models to take advantage of the ever-growing large repertoire of unlabelled remotely-sensed data.

<!-- end of reading notes -->

## Citation

```text
Oluwanisola Ibikunle, Debvrat Varshney, Jilu Li, Maryam Rahnemoonfar, John Paden (2023). EchoViT: Vision Transformers Using Fast-And-Slow Time Embeddings. IGARSS 2023 - 2023 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss52108.2023.10281822
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
