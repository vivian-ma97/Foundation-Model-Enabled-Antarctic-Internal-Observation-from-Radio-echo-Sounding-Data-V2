[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Depth hoar

# ST-SOLOv2: Tracing Depth Hoar Layers in Antarctic Ice Sheet From Airborne Radar Echograms With Deep Learning

**Chuyue Peng, Lei Zheng, Qi Liang, Teng Li, Jiake Wu, Xiao Cheng**

*IEEE Transactions on Geoscience and Remote Sensing* · 2024 · Ref. 13 · 10.1109/tgrs.2024.3480698

[Publisher](https://doi.org/10.1109/tgrs.2024.3480698)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-55)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Depth hoar (DH) forms when there is a strong temperature gradient in the snowpack. In the Antarctic ice sheet (AIS), DH mostly forms during summer insolation. The seasonal regularity provides an age marker for each internal snow/firn layer, which is necessary for estimating surface mass balance (SMB) using ice-penetrating radar (IPR) and ice core. However, little is known about DH inside the AIS because ice drill and snow pit observations are inefficient and sparse. The deployment of the Operation IceBridge (OIB) airborne snow radar has significantly enhanced the field observation dataset. So far, the spatial distribution of DH remains unclear due to the lack of DH extraction over the AIS from OIB snow radar. Based on instance segmentation SOLOv2 and self-attention mechanism Swin Transformer, a DH layer automatic extraction algorithm ST-SOLOv2 is proposed, with AP50 of 0.9 and F1-score of 0.83, outperforms other commonly used instance segmentation networks (SOLOv2, Mask R-CNN, BlendMask, YOLACT, and CondInst). After the proposed preprocessing pipeline, we conduct the ST-SOLOv2 to locate each DH near the surface. Our results suggest DH number increases with elevation and decreases with slope angle from coast to inland. And DH number decreases with surface melting days as melting/freezing cycles obscure snow layering. We present a method for efficiently monitoring the DH distribution that can be used in further studies of snow radar SMB estimation.

## Conclusion

This study presents a method for automatically extracting and indexing DH from snow radar images. The instance segmentation algorithm is introduced into the DH tracking task, and the backbone network is improved based on the self-attention mechanism Swin Transformer. This improves the performance of the baseline network SOLOv2 and outperforms other mainstream instance segmentation networks. The proposed instance segmentation network ST-SOLOv2 overcomes the limitations associated with relying on substantial human resources for annual DH identification. This method achieves automatic stratification identification of DHs, facilitating the analysis of AIS snow/firn stratigraphy and the historical information contained. Additionally, a preprocessing scheme is proposed to highlight the blurred IRH features in snow radar echograms. The experimental results show that the proposed snow radar data processing framework achieves good performance, with an AP50 of 0.9 and an F1-score of 0.83 for ST-SOLOv2, and the self-attention mechanism is shown to surpass the conventional CNN in the layer extraction task.

We generate a large-scale map of DH over the AIS based on radar data obtained by OIB, addressing the knowledge gap regarding its spatial distribution. Results suggest the following:

1）Steep terrain tends to obstruct snow accumulation, so DH is more likely to form in gently sloping and high-elevation areas.

2）Few DHs are detected in the regions with intense surface melt due to the metamorphism of snow layers in thaw/freeze cycles.

The method proposed in this study will be further applied to the study of SMB estimation on the ice sheet surface based on OIB snow radar data, to enrich the available SMB in-situ observations and investigate SMB variations at small scales.

<!-- end of reading notes -->

## Citation

```text
Chuyue Peng, Lei Zheng, Qi Liang, Teng Li, Jiake Wu, Xiao Cheng (2024). ST-SOLOv2: Tracing Depth Hoar Layers in Antarctic Ice Sheet From Airborne Radar Echograms With Deep Learning. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2024.3480698
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
