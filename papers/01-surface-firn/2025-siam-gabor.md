[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Crevasses

# Siam-Gabor-ResNet Used for Crevasse Detection With Ground-Penetrating Radar Data

**Deyuan Chen, Min Wang, Wei Wu, Dezheng Ji, Bo Zhao, Xiaojun Liu, Xiangbin Cui, Yan Liu**

*IEEE Transactions on Geoscience and Remote Sensing* · 2025 · Ref. 80 · 10.1109/tgrs.2025.3575735

[Publisher](https://doi.org/10.1109/tgrs.2025.3575735)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-57)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Crevasse detection is crucial for glacier and climate research, and provides essential guidance for activities in glacier regions. Ground-penetrating radar (GPR) and machine learning are used to automatically detect crevasse. In this study, a Siam-Gabor-ResNet deep learning framework is proposed to detect crevasse automatically using GPR data. A contrast learning with the Siamese network framework is proposed to improve the accuracy of crevasse detection, which aims to increase the feature similarity between crevasses while simultaneously enhancing the feature distinctiveness between crevasse and continuous snow layers. Additionally, a trainable Gabor-ResNet feature extraction module is built by integrating the Gabor filter bank into the ResNet network and used to further reduce the complexity of model training while extracting multiscale features in a real-time manner. Experiments are performed on the Greenland dataset and the 2015 McMurdo dataset, which illustrate the effectiveness of the proposed method. The average accuracy rate (AR) of crevasse detection reaches 94.38%, which can detect the narrowest crevasse (0.6 m) in two datasets, with an average detection time of only 6.8 ms. The experimental results show that the proposed method can detect crevasse in real time, automatically, and accurately.

## Conclusion

In this article, we proposed a Gabor-based ResNet model based on the Siamese network for multiorientation crevasse detection on GPR data. The method used the learnable Gabor function to replace the first layer of ResNet-18 to enhance performance in texture feature extraction. Leveraging the Siamese network and well-designed loss function, the proposed method provides improved performance on two GPR datasets. The experimental results show that the Siam-Gabor-ResNet-18 model can detect crevasse in real time with high accuracy and RR while keeping a low FAR.

<!-- end of reading notes -->

## Citation

```text
Deyuan Chen, Min Wang, Wei Wu, Dezheng Ji, Bo Zhao, Xiaojun Liu, Xiangbin Cui, Yan Liu (2025). Siam-Gabor-ResNet Used for Crevasse Detection With Ground-Penetrating Radar Data. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2025.3575735
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
