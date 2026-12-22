[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer tracing

# Tracing Englacial Layers in Radargram via Semi-supervised Method: A Preliminary Result

**Atefeh Jebeli, Bayu Adhi Tama, Sanjay Purushotham, Vandana P. Janeja**

*Proceedings of the AAAI Symposium Series* · 2024 · Ref. 91 · 10.1609/aaaiss.v2i1.27653

[Publisher](https://doi.org/10.1609/aaaiss.v2i1.27653)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-67)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The melting of ice sheets significantly contributes to sea level rise, highlighting the crucial need to comprehend the structure of ice for climate benefits. The stratigraphy of ice sheets revealed through ice layer radargrams gives us a window into historical depth-age correlations and accumulation rates. Harnessing this knowledge is not only crucial for interpreting both past and present ice dynamics, especially concerning the Greenland ice sheet, but also for making informed decisions to mitigate the impacts of climate change. Ice layer tracing is prevalently conducted using manual or semi-automatic approaches, requiring significant time and expertise. This study aims to address the need for efficient and precise tracing methods in a two-step process. This is achieved by utilizing an unsupervised annotation method (i.e., ARESELP) to train deep learning models, thereby reducing the need for extensive and time-consuming manual annotations. Four prominent deep learning-based segmentation techniques, namely U-Net, U-Net+VGG19, U-Net+Inception, and Attention U-Net, are benchmarked. Additionally, various thresholding methods such as binary, Otsu, and CLAHE have been explored to achieve optimal enhancement for the true label annotation images. Our preliminary experiments indicate that the combination of attention U-Net with specific processing techniques yields the best performance in terms of the binary IoU metric.

## Conclusion

This study introduces a two-step approach for automating the annotation of ice layers in radargrams. Initially, we utilized the ARESELP unsupervised method to generate ice layer annotations. However, due to the method’s limited applicability — constrained to specific years of radargrams — we transitioned to a deep learning-based segmentation technique. This approach allows the model, once trained on the generated annotations, to swiftly predict ice layers on radargrams from a wider range of years. Our preliminary investigation assessed four well-known deep learning models, such as U-Net, U-Net+VGG19, U-Net+Inception, and Attention U-Net. In addition to this, we explored various pixel thresholding techniques to enhance the quality of our ground truth images. Given the preliminary stage of this research, our immediate focus lies in refining the unsupervised annotations, devising automated metrics for their evaluation, and working closely with domain experts to get better evaluations. Future studies may delve deeper, potentially introducing advanced segmentation models, such as transformer architectures.

<!-- end of reading notes -->

## Citation

```text
Atefeh Jebeli, Bayu Adhi Tama, Sanjay Purushotham, Vandana P. Janeja (2024). Tracing Englacial Layers in Radargram via Semi-supervised Method: A Preliminary Result. Proceedings of the AAAI Symposium Series. https://doi.org/10.1609/aaaiss.v2i1.27653
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
