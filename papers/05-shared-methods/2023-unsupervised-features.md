[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Representation learning

# An Enhanced Unsupervised Feature Learning Framework For Radar Sounder Signal Segmentation

**Raktim Ghosh, Francesca Bovolo**

*IGARSS 2023 - 2023 IEEE International Geoscience and Remote Sensing Symposium* · 2023 · Further reading · 10.1109/igarss52108.2023.10281869

[Publisher](https://doi.org/10.1109/igarss52108.2023.10281869)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-16)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Unsupervised semantic segmentation is the method of discovering meaningful semantic contents within the image domain without using any labelled information. The learned semantic contents are then decomposed into distinct semantic segments with known ontology. The core task of an unsupervised feature learning algorithm is to produce dense features for every pixel with rich semantic content to form distinct clusters with compact information for the downstream task. In this work, we extend the previously developed Self-Supervised Transformer with Energy-based Graph Optimization (STEGO) architecture by integrating a convolution-based Expansive Network in the decoder along with the spatial similarity loss function for radar sounder signal segmentation. Experimental results on the MultiChannel Coherent Radar Depth Sounder (MCoRDS) data confirm the capability of the proposed unsupervised segmentation method.

## Conclusion

In this work, we develop an extended unsupervised feature learning framework (ESTEGO) for semantic segmentation of radar sounder signals. The architecture showed that the self-supervised vision transformer-based visual backbone yields rich semantic contexts for performing unsupervised segmentation tasks on radar sounder signals by integrating the lightweight modules with suitable loss functions. We integrated the Expansive Network with STEGO along with the spatial similarity loss function to the contrastive correlation loss. Experimental results on MCoRDS data demonstrate the potential of our unsupervised segmentation method to classify the radar sounder signal with distinct targets. ESTEGO achieved OA of 0.8130 without any labelled information, which is quite significant and comparable with respect to the heavily parameterized supervised segmentation methods. The potential of ESTEGO approach could be explored for different remote sensing sensors. In future work, we will incorporate a priori physics-based information to improve the accuracy of unsupervised segmentation tasks.

<!-- end of reading notes -->

## Citation

```text
Raktim Ghosh, Francesca Bovolo (2023). An Enhanced Unsupervised Feature Learning Framework For Radar Sounder Signal Segmentation. IGARSS 2023 - 2023 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss52108.2023.10281869
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
