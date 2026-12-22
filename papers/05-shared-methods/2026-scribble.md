[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Sparse labels

# Semi-Supervised Semantic Segmentation of Radar Sounder Data With Scribble Annotations

**Milkisa T. Yebasse, Lorenzo Bruzzone**

*IEEE Geoscience and Remote Sensing Letters* · 2026 · Further reading · 10.1109/lgrs.2025.3646000

[Publisher](https://doi.org/10.1109/lgrs.2025.3646000)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-56)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Automatic semantic segmentation of a radar sounder (RS) data is a critical task for analyzing subsurface structures in planetary and terrestrial studies. In this context, one of the major issues for the development of deep learning models for semantic segmentation is the lack of labeled data, which affects the training of neural architectures. In this letter, we propose a semi-supervised (SS) learning method that leverages scribble annotations, including points, diagonal lines, and polygons, alongside pseudo-labels generated from unlabeled data. To ensure the reliability of pseudo-labels, we propose selecting them based on confidence and spatial proximity constraints. To validate our method, we performed extensive experiments on terrestrial and planetary datasets. The results demonstrate that our approach consistently outperforms existing SS methods when trained on scribble annotations. In particular, the proposed method trained on diagonal scribbles yields the highest overall accuracy (OA) of 99.4% on the terrestrial dataset and 94.7% on the planetary dataset. These findings indicate that the proposed method achieves performance comparable to that of the fully supervised (FS) methods trained on dense annotations, while significantly reducing labeling costs.

## Conclusion

In this letter, we demonstrated the effectiveness of leveraging scribble annotations for the semantic segmentation of RS data. By combining sparse scribble labels with pseudo-labels generated for unlabeled data, our method achieves high segmentation accuracy while significantly reducing annotation effort. Among the different types of scribble annotations evaluated, diagonal scribbles consistently outperformed other shapes, such as points, near-horizontal scribbles, and polygons, particularly in limited training data conditions. Notably, diagonal scribble achieved performance comparable to dense annotations on both the considered MCoRDS-1 and SHARAD datasets. Although dense annotations provide the highest accuracy, they are often difficult to obtain due to the extensive labeling effort required. Thus, the proposed approach offers a scalable and cost-effective solution for processing large RS datasets. As future work, we plan to extend the proposed framework to RS data with sparse, discontinuous, and geologically complex subsurface structures to further validate the robustness of diagonal scribbles. Additionally, we aim to explore graph-based models and position-aware loss functions to improve segmentation accuracy and generalization across diverse terrains.

<!-- end of reading notes -->

## Citation

```text
Milkisa T. Yebasse, Lorenzo Bruzzone (2026). Semi-Supervised Semantic Segmentation of Radar Sounder Data With Scribble Annotations. IEEE Geoscience and Remote Sensing Letters. https://doi.org/10.1109/lgrs.2025.3646000
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
