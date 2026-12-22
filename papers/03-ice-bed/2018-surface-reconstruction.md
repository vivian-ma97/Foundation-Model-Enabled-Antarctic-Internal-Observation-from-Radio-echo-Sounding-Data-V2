[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Reconstruction

# Multi-task Spatiotemporal Neural Networks for Structured Surface Reconstruction

**Mingze Xu, Chenyou Fan, John D. Paden, Geoffrey C. Fox, David J. Crandall**

*2018 IEEE Winter Conference on Applications of Computer Vision (WACV)* · 2018 · Ref. 101 · 10.1109/wacv.2018.00144

[Publisher](https://doi.org/10.1109/wacv.2018.00144)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-49)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Deep learning methods have surpassed the performance of traditional techniques on a wide range of problems in computer vision, but nearly all of this work has studied consumer photos, where precisely correct output is often not critical. It is less clear how well these techniques may apply on structured prediction problems where fine-grained output with high precision is required, such as in scientific imaging domains. Here we consider the problem of segmenting echogram radar data collected from the polar ice sheets, which is challenging because segmentation boundaries are often very weak and there is a high degree of noise. We propose a multi-task spatiotemporal neural network that combines 3D ConvNets and Recurrent Neural Networks (RNNs) to estimate ice surface boundaries from sequences of tomographic radar images. We show that our model outperforms the state-of-the-art on this problem by (1) avoiding the need for hand-tuned parameters, (2) extracting multiple surfaces (ice-air and ice-bed) simultaneously, (3) requiring less non-visual metadata, and (4) being about 6 times faster.

## Conclusion

We have presented an effective and efficient framework for reconstructing smoothed and structured 3D surfaces from sequences of tomographic images using deep networks. Our approach shows significant improvements over existing techniques: (1) extracts and reconstructs different material boundaries simultaneously; (2) avoids the need for extra evidence from other instruments or human experts; and (3) improves the feasibility of analyzing large-scale datasets by significantly decreasing the running time.

<!-- end of reading notes -->

## Citation

```text
Mingze Xu, Chenyou Fan, John D. Paden, Geoffrey C. Fox, David J. Crandall (2018). Multi-task Spatiotemporal Neural Networks for Structured Surface Reconstruction. 2018 IEEE Winter Conference on Applications of Computer Vision (WACV). https://doi.org/10.1109/wacv.2018.00144
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
