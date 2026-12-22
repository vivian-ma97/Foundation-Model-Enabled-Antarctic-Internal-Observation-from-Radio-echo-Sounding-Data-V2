[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Subsurface targets

# End-to-End Classification Network for Ice Sheet Subsurface Targets in Radar Imagery

**Yiheng Cai, Shaobin Hu, Shinan Lang, Yajun Guo, Jiaqi Liu**

*Applied Sciences* · 2020 · Ref. 84 · 10.3390/app10072501

[Publisher](https://doi.org/10.3390/app10072501)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-36)

Also relevant to [Englacial layers & internal structures](../../papers/02-englacial-layers/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Sea level rise, caused by the accelerated melting of glaciers in Greenland and Antarctica in recent decades, has become a major concern in the scientific, environmental, and political arenas. A comprehensive study of the properties of the ice subsurface targets is particularly important for a reliable analysis of their future evolution. Newer deep learning techniques greatly outperform the traditional techniques based on hand-crafted feature engineering. Therefore, we propose an efficient end-to-end network for the automatic classification of ice sheet subsurface targets in radar imagery. Our network uses bilateral filtering to reduce noise and consists of ResNet module, improved Atrous Spatial Pyramid Pooling (ASPP) module, and decoder module. With radar images provided by the Center of Remote Sensing of Ice Sheets (CReSIS) from 2009 to 2011 as our training and testing data, experimental results confirm the robustness and effectiveness of the proposed network in radargram.

## Conclusion

In this paper, we have presented a novel method for the automatic classification of ice sheet subsurface targets, which can automatically divide the radar images into various categories for analysis of ice sheet characteristics and therefore solve the time-consuming problem of ice radar image data analysis. Our methodology, which uses ResNet and improved ASPP modules to extract multi-scale features, and utilizes the decoder module to fuse high-level semantic features and low-level features, can accurately classify ice radar images at the pixel level. Improvements we make to the ASPP and decoder modules, as well as the employment of bilateral filtering, resulted in less noisy radar images and, subsequently, better classification performance with CReSIS radar image data from 2009 to 2011.

<!-- end of reading notes -->

## Citation

```text
Yiheng Cai, Shaobin Hu, Shinan Lang, Yajun Guo, Jiaqi Liu (2020). End-to-End Classification Network for Ice Sheet Subsurface Targets in Radar Imagery. Applied Sciences. https://doi.org/10.3390/app10072501
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
