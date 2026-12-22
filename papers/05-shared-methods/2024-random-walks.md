[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Representation learning

# An Approach to Semantic Segmentation of Radar Sounder Data Based on Unsupervised Random Walks and User-Guided Label Propagation

**Jordy Dal Corso, Lorenzo Bruzzone**

*IEEE Transactions on Geoscience and Remote Sensing* · 2024 · Further reading · 10.1109/tgrs.2024.3458188

[Publisher](https://doi.org/10.1109/tgrs.2024.3458188)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-12)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar sounders (RSs) are utilized for the analysis of subsurface of Earth and other planets. Data acquired from RS can be processed to obtain radargrams, which are 2-D arrays containing the backscattered echo power received by the radar after sending pulses toward the surface. The study of radargrams offers crucial insights for the geological interpretation of the history of planets and for the monitoring of ice layers in glacial regions. Deep learning (DL) has emerged as a powerful tool for the automatic feature extraction and analysis of radargrams; yet, they are still treated as conventional images. We propose a novel methodology for the semantic segmentation of RS data based on a two-step approach. The rationale of this methodology is exploiting the spatial horizontal correlation that exists among radargram features, which is an important property that distinguishes these data from standard images. In the first step, an encoder is trained in an unsupervised way, exploiting random walks to learn meaningful representations of sequential features within radargrams. In the second step, few reference labeled samples allows the model to propagate the labels to the full radargram. We also introduce a metric to quantify the degree of horizontal correlation among features, and we use it to find the grounding zone in coastal radargrams of polar areas. We test our methodology on two datasets obtained by the multichannel coherent radar depth sounder (MCoRDS) RS and a dataset from the orbital RS shallow radar (SHARAD) and we discuss the very promising results.

## Conclusion

In this article, we have presented a novel methodology for the segmentation of RS data which utilizes a graph built on radargrams according to similarity between patches. Random walks are used to train in an unsupervised way an encoder at learning meaningful representation of patches which encapsulate information on horizontal structures within the subsurface and label propagation is later exploited to propagate the labels of a reference segmentation map to the full radargram. For the first time, we introduced an unsupervised training phase which is tailored to the sequential structure of radargrams. We exploit the distinctive characteristics that set radargrams apart from conventional images, especially the strong horizontal correlation between features and the relational features that exist among classes. We validated the methodology on three datasets from different instruments and the results depict the high degree of fidelity between predictions and ground truth. In particular, the model is able to track the main horizontally extended areas and boundaries between classes by propagating a single reference segmentation, possibly user provided in real time. This sets apart our methodology from the previous DL literature in the RS field: we exploit labels of small fractions of the dataset and we make use of them only at test time. This has two main advantages. First, it does not tailor the training step to labels, enabling a fully unsupervised training and the learning of features that are not aligned to any specific segmentation map. Second, we allow users to choose the initial segmentation in the test phase, allowing for multiple “correct” segmentation maps to be propagated on a single radargram. Comparative results show how our unsupervised training step followed by the label propagation guided by users leads to results that are comparable with the state-of-the-art supervised techniques while employing lighter encoders and allowing flexibility in the segmentation map. We strongly believe DL could help experts in the field of RSs to process information automatically and we stand in the direction of a methodology that can bridge the gap between a fully manual analysis and a DL-driven technique. We argue that inference tailored to user-provided prompts can lead to results which are more explainable and useful in the eyes of experts. In future research, we aim at exploring the applicability of a sequence-based unsupervised training on larger datasets composed of radargrams from multiple instruments, in order to obtain a foundation model for the RS field which extends its capabilities to multiple use cases beyond semantic segmentation.

<!-- end of reading notes -->

## Citation

```text
Jordy Dal Corso, Lorenzo Bruzzone (2024). An Approach to Semantic Segmentation of Radar Sounder Data Based on Unsupervised Random Walks and User-Guided Label Propagation. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2024.3458188
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
