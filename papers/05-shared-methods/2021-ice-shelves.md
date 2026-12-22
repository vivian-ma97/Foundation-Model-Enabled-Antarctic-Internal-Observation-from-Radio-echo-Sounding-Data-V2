[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Segmentation

# Automatic Segmentation of Ice Shelves with Deep Learning

**Miguel Hoyo García, Elena Donini, Francesca Bovolo**

*2021 IEEE International Geoscience and Remote Sensing Symposium IGARSS* · 2021 · Further reading · 10.1109/igarss47720.2021.9553610

[Publisher](https://doi.org/10.1109/igarss47720.2021.9553610)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-24)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar sounders (RSs) provide information on the subsurface of the cryosphere through the use of electromagnetic (EM) signals by producing radargrams. Radargrams are used to detect and analyze relevant targets in the subsurface of icy regions. Up to now, studies of the subsurface structure of the cryosphere with radargrams have been conducted manually or applying semiautomatic techniques. However, these techniques present efficiency and adaptability disadvantages. To overcome these issues, we propose automatic analysis techniques for radargrams of icy regions based on deep learning (DL). Experimental analysis is conducted for the automatic segmentation of areas of interest in radargrams of ice shelves of coastal areas acquired by the radar sounder MCoRDS2.

## Conclusion

This paper proposes a technique to automatically identify the
classes of radargrams acquired in the cryosphere. Including
the floating ice, which is identified by the network and
could be employed to estimate its thickness in different periods.
This is key to estimate the evolution of the volume of an
ice shelf caused by ice melting in the framework of climate
change since the floating ice is the most sensitive area. In this work, a CAE is trained from scratch and uses a small amount
of labeled data for training with respect to other image segmentation
approaches using CNNs. The CAE reaches a high
performance in the segmentation of radargrams by their geological
structure into five classes.
As future work, we plan to compare this approach with
other pretrained DL architectures using transfer learning techniques
to adapt them to this domain. In addition, we aim to
demonstrate its effectiveness on a larger number of classes in
radargrams of both icy and arid areas.

<!-- end of reading notes -->

## Citation

```text
Miguel Hoyo García, Elena Donini, Francesca Bovolo (2021). Automatic Segmentation of Ice Shelves with Deep Learning. 2021 IEEE International Geoscience and Remote Sensing Symposium IGARSS. https://doi.org/10.1109/igarss47720.2021.9553610
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
