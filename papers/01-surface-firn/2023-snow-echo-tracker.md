[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Snow layers

# Snow Radar Echogram Layer Tracker: Deep Neural Networks for radar data from NASA Operation IceBridge

**Oluwanisola Ibikunle, Hara Madhav Talasila, Debvrat Varshney, John D. Paden, Jilu Li, Maryam Rahnemoonfar**

*2023 IEEE Radar Conference (RadarConf23)* · 2023 · Ref. 83 · 10.1109/radarconf2351548.2023.10149734

[Publisher](https://doi.org/10.1109/radarconf2351548.2023.10149734)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-64)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

This paper documents the performance of two deep learning models developed to automatically track internal layers in Snow Radar echograms. A novel iterative RowBlock approach is developed to circumvent the small training-data problem peculiar to radar data by recasting pixel-wise dense prediction problem as a multi-class classification task with millions of training data. The proposed models, Skip_MLP and LSTM_PE, achieved tracking accuracies of 81.2% and 87.9%, respectively, on echograms from the dry snow zone in Greenland. Moreover, 96.7% and 97.3% of the errors are less than or equal to two pixels for both models respectively. The tracked layers were used to estimate annual accumulation over two decades and compared with Regional Atmosphere Model (MAR) estimates to yield a coefficient of determination of 0.943, thus validating this approach.

## Conclusion

Automatic internal layer trackers are important to extract spatiotemporal accumulation information captured by Snow Radar echograms. We created a large ColumnPatch dataset required to train deep learning models capable of tracking internal layers using the RowBlock approach. These models can also be applied in the active learning paradigm to pave the way for creating a large, fully-labelled Snow Radar dataset that can be utilized for training deep learning models that are generalizable to various radar sensors and various snow facies, such as the ablation and wet snow zones. We have been applying the models to more flight lines in order to provide the scientific community with a more comprehensive fully-labelled dataset to use as a standard reference.

<!-- end of reading notes -->

## Citation

```text
Oluwanisola Ibikunle, Hara Madhav Talasila, Debvrat Varshney, John D. Paden, Jilu Li, Maryam Rahnemoonfar (2023). Snow Radar Echogram Layer Tracker: Deep Neural Networks for radar data from NASA Operation IceBridge. 2023 IEEE Radar Conference (RadarConf23). https://doi.org/10.1109/radarconf2351548.2023.10149734
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
