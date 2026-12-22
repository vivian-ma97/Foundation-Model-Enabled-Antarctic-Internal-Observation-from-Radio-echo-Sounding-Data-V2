[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Segmentation

# TransSounder: A Hybrid TransUNet-TransFuse Architectural Framework for Semantic Segmentation of Radar Sounder Data

**Raktim Ghosh, Francesca Bovolo**

*IEEE Transactions on Geoscience and Remote Sensing* · 2022 · Ref. 115 · 10.1109/tgrs.2022.3180761

[Publisher](https://doi.org/10.1109/tgrs.2022.3180761)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-68)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar sounders (RSs) are nadir-looking sensors operating in high frequency (HF) or very high frequency (VHF) bands that profile subsurface targets to retrieve miscellaneous scientific information. Due to the complex electromagnetic interaction between backscattered returns, the interpretation of RS data is challenging. The investigations of ice-sheet subsurface structures require automatic techniques to account for both the sequential spatial distribution of subsurface targets and relevant statistical properties embedded in RS signals. Automatic techniques exist for characterizing these targets either related to probabilistic inference models or convolutional neural network (CNN) deep learning methods. Unfortunately, CNN-based methods capture local spatial context and merely model the global spatial context. In contrast to CNN, the transformer-based models are reliable architectures for capturing long-range sequence-to-sequence global spatial contextual prior. Motivated by the aforementioned fact, we propose a novel transformer-based semantic segmentation architecture named TransSounder to effectively encode the sequential structures of the RS signals. The TransSounder was constructed on a hybrid TransUNet-TransFuse architectural framework to systematically augment the modules from TransUNet and TransFuse architectures. Experimental results obtained using the Multichannel Coherent Radar Depth Sounder (MCoRDS) dataset confirms the robustness and capability of transformers to accurately characterize the different subsurface targets.

## Conclusion

In this article, we constructed a novel transformer-based architectural framework named TransSounder by utilizing the distinct modules from recently developed TransUNet and TransFuse architectures. For the first time, we explored the potential of transformer-based semantic segmentation architectures in the pixelwise classification of radargrams. The transformers model the long-range sequential dependence between local spatial contexts that is important for radargrams as RS signals inherently depict sequential structures in the signal. However, transformers lack the ability to model the local spatial contexts, whereas CNN models the high-dimensional local spatial context more accurately. Thus, the TransSounder architecture employs a joint CNN-transformer module as an encoder and utilizes the BiFusion module in the decoder architecture.

Experimental results on the MCoRDS dataset confirm that transformers have the potential to capture the long-range sequential dependence more effectively than CNN-based segmentation networks. The TransSounder achieved the highest OA of 0.9945. Visual interpretation revealed that the TransSounder inherently preserves the spatial details more accurately due to the joint CNN-transformer encoder network and the BiFusion modules incorporated in the decoder network. However, in this research work, the task is customized for a fixed sequence in which the target structure depicts a similar spatial pattern throughout the range of the RS signals. We will explore the applicability of transformer-based segmentation methods (supervised and unsupervised) on different datasets with varying instrument parameters for better generalizability. The augmentation techniques by utilizing different distributions of added noise, and physics-based artificial electromagnetic interference (EMI), will be explored in the future research.

<!-- end of reading notes -->

## Citation

```text
Raktim Ghosh, Francesca Bovolo (2022). TransSounder: A Hybrid TransUNet-TransFuse Architectural Framework for Semantic Segmentation of Radar Sounder Data. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2022.3180761
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
