[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Boundary detection

# Accurate prediction of ice surface and bottom boundary based on multi-scale feature fusion network

**Yiheng Cai, Fuxing Wan, Shaobin Hu, Shinan Lang**

*Applied Intelligence* · 2022 · Ref. 100 · 10.1007/s10489-022-03362-1

[Publisher](https://doi.org/10.1007/s10489-022-03362-1)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-09)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Identifying the locations of ice surface and bottom boundary in the radar imagery enables the calculation of ice sheet thickness, which is one of important inputs for ice-sheet modelling and global climate research. Therefore, accurate predictions of the boundaries can contribute to improve the accuracy of global climate analysis and sea level prediction. However, an accurate boundary detection in radar sounder data collected from the polar ice sheet has still been a challenge because the boundaries of the ice layer are usually very weak and noisy, and subglacial topography is highly variable. In recent years, the deep learning methods have surpassed the performances of traditional technology and helped to overcome a series of problems, including image boundary segmentation and target detection. This paper proposes a multi-scale feature fusion network (MFFN) for boundary detection of ice sheet radar echograms, where the ground truth supervises the output of the network at different stages, rather than the output of the last layer of the network. Also, a multi-scale convolution module (MCM) is introduced to learn the rich multi-scale representation of each network stage from shallow to deep, which uses convolution with different dilation rates to obtain multi-scale features. Furthermore, an improved loss function makes the proposed MFFN more effective to solve the sample imbalance problem of boundary detection, and further improves the accuracy of boundary detection. The proposed method is verified experimentally using the radar echograms from 2009 provided by the Center of Remote Sensing of Ice Sheets (CReSIS) that are used as training and test data. In the experiments, the proposed MFFN not only achieves state-of-the-art boundary detection accuracy on the test set but also improves the visual effect by generating fine boundaries.

## Conclusion

This paper proposes an MFFN for boundary detection of ice sheet radar echograms. The proposed MFFN obtains the multi-scale hierarchical features with specific supervision in each network stage and learns more rich multi-scale information representation of each stage by introducing the MCM. Furthermore, a simple and effective loss function (CE-focal loss) is proposed to solve two imbalance problems in edge detection, and further improves the accuracy of boundary detection. The conducted ablation studies demonstrate the importance of multi-scale structure and loss function for edge detection, and experiment results show that the proposed method is superior to other deep learning methods. The proposed method can be used to obtain accurate boundaries of ice sheet radar images. In the future, we will improve the boundary detection accuracy of ice sheet images containing faint boundaries by using image preprocessing technology to enhance the quality of images, and try to design a lightweight deep neural network to improve the efficiency by introducing convolution modules with fewer parameters to replace the standard convolutions.

<!-- end of reading notes -->

## Citation

```text
Yiheng Cai, Fuxing Wan, Shaobin Hu, Shinan Lang (2022). Accurate prediction of ice surface and bottom boundary based on multi-scale feature fusion network. Applied Intelligence. https://doi.org/10.1007/s10489-022-03362-1
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
