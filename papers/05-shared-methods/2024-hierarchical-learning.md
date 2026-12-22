[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Representation learning

# Hierarchical Learning for the Unsupervised Segmentation of Radar Sounder Data Acquired on the Cryosphere

**Elena Donini, Francesca Bovolo**

*IGARSS 2024 - 2024 IEEE International Geoscience and Remote Sensing Symposium* · 2024 · Further reading · 10.1109/igarss53475.2024.10642331

[Publisher](https://doi.org/10.1109/igarss53475.2024.10642331)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-40)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

In the radar sounder literature, extracting subsurface geological information relies on supervised deep learning with large labeled datasets. While some methods reduce the need for extensive labels through weak supervision, there remains a gap in the availability of unsupervised segmentation techniques. This paper proposes a novel method for unsupervised radargram segmentation based on incremental learning (IL). The method involves the prior geophysical modeling of the cryosphere subsurface targets into a class hierarchy. Through several IL steps, a network is trained to progressively extract semantically meaningful features that are analyzed to compute the segmentation map. Each step refines the segmentation map by considering the new targets from the following level of the class hierarchy that details the targets at the previous level. To enhance the training process, contrastive learning is incorporated, along with techniques for distilling information from prior iterations to recall the network the properties of previously seen classes. To validate the effectiveness of the proposed method, we conducted successful experiments on MCoRDS-3 data acquired in Greenland.

## Conclusion

The paper proposes a method based on an incremental learning strategy that segments new classes with increasing incremental learning steps. The training strategy exploits a proxy task and contrastive learning to enhance the quality of the semantic features extracted by the network. We also propose to distill the knowledge of previous incremental learning steps to avoid catastrophic forgetting. The results validated the proposed method in segmenting MCoRDS-3 radargrams acquired on Greenland, considering new detailed classes at each incremental step. The incremental steps are critically linked to the number of classes in the defined hierarchy and the level of detail (number of targets) desired for the segmentation map.

In future works, we plan to use a more complex class hierarchy of the subsurface targets and analyze the error propagation in the segmentation maps.

<!-- end of reading notes -->

## Citation

```text
Elena Donini, Francesca Bovolo (2024). Hierarchical Learning for the Unsupervised Segmentation of Radar Sounder Data Acquired on the Cryosphere. IGARSS 2024 - 2024 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss53475.2024.10642331
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
