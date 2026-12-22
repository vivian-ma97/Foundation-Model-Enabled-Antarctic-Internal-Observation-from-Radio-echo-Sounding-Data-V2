[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Boundary detection

# Attention Multi-Scale Network for Automatic Layer Extraction of Ice Radar Topological Sequences

**Yiheng Cai, Dan Liu, Jin Xie, Jingxian Yang, Xiangbin Cui, Shinan Lang**

*Remote Sensing* · 2021 · Ref. 114 · 10.3390/rs13122425

[Publisher](https://doi.org/10.3390/rs13122425)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-18)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Analyzing the surface and bedrock locations in radar imagery enables the computation of ice sheet thickness, which is important for the study of ice sheets, their volume and how they may contribute to global climate change. However, the traditional handcrafted methods cannot quickly provide quantitative, objective and reliable extraction of information from radargrams. Most traditional handcrafted methods, designed to detect ice-surface and ice-bed layers from ice sheet radargrams, require complex human involvement and are difficult to apply to large datasets, while deep learning methods can obtain better results in a generalized way. In this study, an end-to-end multi-scale attention network (MsANet) is proposed to realize the estimation and reconstruction of layers in sequences of ice sheet radar tomographic images. First, we use an improved 3D convolutional network, C3D-M, whose first full connection layer is replaced by a convolution unit to better maintain the spatial relativity of ice layer features, as the backbone. Then, an adjustable multiscale module uses different scale filters to learn scale information to enhance the feature extraction capabilities of the network. Finally, an attention module extended to 3D space removes a redundant bottleneck unit to better fuse and refine ice layer features. Radar sequential images collected by the Center of Remote Sensing of Ice Sheets in 2014 are used as training and testing data. Compared with state-of-the-art deep learning methods, the MsANet shows a 10% reduction (2.14 pixels) on the measurement of average mean absolute column-wise error for detecting the ice-surface and ice-bottom layers, runs faster and uses approximately 12 million fewer parameters.

## Conclusion

We propose the MsANet framework to extract and reconstruct ice layers from radar topological sequences at less cost. The MsANet combines multi-scale and attention modules, using an improved 3D convolution network as the backbone, to better learn the scale information of key features extracted from the ice-surface and ice-bottom layers to estimate them. Experiments showed that, compared to state-of-the-art DL methods, the MsANet can better learn the constraints between ice layers and it has better performance in the extraction of clear boundaries, its estimation of ice layers on the edges of images is closer to the ground truth and it can identify parts of ambiguous ice layer structures. However, the extraction ability of bedrock is poor, perhaps due to the lack of a learning relationship of wide-range topological sequences. Our future work will further consider the integration of wide-range topological sequence relationships to optimize the extraction of the location of the ice-bedrock layer and take into account the convolution long short-term memory network to gain better performance.

<!-- end of reading notes -->

## Citation

```text
Yiheng Cai, Dan Liu, Jin Xie, Jingxian Yang, Xiangbin Cui, Shinan Lang (2021). Attention Multi-Scale Network for Automatic Layer Extraction of Ice Radar Topological Sequences. Remote Sensing. https://doi.org/10.3390/rs13122425
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
