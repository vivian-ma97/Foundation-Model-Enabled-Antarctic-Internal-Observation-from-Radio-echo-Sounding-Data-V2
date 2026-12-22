[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer thickness

# Deep Ice Layer Tracking and Thickness Estimation using Fully Convolutional Networks

**Debvrat Varshney, Maryam Rahnemoonfar, Masoud Yari, John Paden**

*2020 IEEE International Conference on Big Data (Big Data)* · 2020 · Ref. 92 · 10.1109/bigdata50022.2020.9378070

[Publisher](https://doi.org/10.1109/bigdata50022.2020.9378070)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-30)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Global warming is rapidly reducing glaciers and ice sheets across the world. Real time assessment of this reduction is required so as to monitor its global climatic impact. In this paper, we introduce a novel way of estimating the thickness of each internal ice layer using Snow Radar images and Fully Convolutional Networks. The estimated thickness can be used to understand snow accumulation each year. To understand the depth and structure of each internal ice layer, we perform multiclass semantic segmentation on radar images, which hasn't been performed before. As the radar images lack good training labels, we carry out a pre-processing technique to get a clean set of labels. After detecting each ice layer uniquely, we calculate its thickness and compare it with the processed ground truth. This is the first time that each ice layer is detected separately and its thickness calculated through automated techniques. Through this procedure we were able to estimate the ice-layer thicknesses within a Mean Absolute Error of approximately 3.6 pixels. Such a Deep Learning based method can be used with ever-increasing datasets to make accurate assessments for cryospheric studies.

## Conclusion

Global warming is rapidly melting glaciers and ice sheets across the world. This calls for automated accurate methods which can process the large amount of data that is available from Earth observation. In this paper, we use Snow Radar data to track internal ice sheets and estimate the thickness of each layer. More specifically, we mitigate some of the challenges of the data set and its ground truth by a set of pre-processing techniques. We also use state-of-the-art fully convolutional networks to understand the pixel-wise distribution and extent of each ice-layer. By using this methodology, we are able to estimate the thickness of these layers within a Mean Absolute Error of 3 to 4 pixels.

Even a slight change in the polar ice-sheets can be devastating for the world. Our work can thus be expanded by incorporating datasets from multiple years, and creating data-driven, real-time monitoring solutions which can go beyond label ambiguities.

<!-- end of reading notes -->

## Citation

```text
Debvrat Varshney, Maryam Rahnemoonfar, Masoud Yari, John Paden (2020). Deep Ice Layer Tracking and Thickness Estimation using Fully Convolutional Networks. 2020 IEEE International Conference on Big Data (Big Data). https://doi.org/10.1109/bigdata50022.2020.9378070
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
