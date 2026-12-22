[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Snow thickness

# Learning Snow Layer Thickness Through Physics Defined Labels

**Debvrat Varshney, Oluwanisola Ibikunle, John Paden, Maryam Rahnemoonfar**

*IGARSS 2022 - 2022 IEEE International Geoscience and Remote Sensing Symposium* · 2022 · Ref. 82 · 10.1109/igarss46834.2022.9884370

[Publisher](https://doi.org/10.1109/igarss46834.2022.9884370)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-44)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Increasing global temperatures are adversely affecting the polar ice sheets and contributing to sea level rise. The situation requires constant monitoring and analysis of the change in thickness of snow layers accumulated on top of ice sheets. The monitoring can be performed through radar sensors, but current methods aren't efficient enough to process the radar images since they are noisy, and lack quality annotations, which are required by state-of-the-art deep learning algorithms. In this work, we show that first learning the thickness of snow layers simulated through a physical model helps in building robust deep learning networks. Specifically we show that transfer learning from a network trained with physics-defined labels improves snow layer thickness estimates by 6-29% on the test set.

## Conclusion

In this paper, we addressed the problem of snow layer thickness estimation with the help of regression networks. Specifically, we showed that if we pretrain the convolutional neural networks with physically consistent simulated labels corresponding to snow depths, and later fine tune them with actual (manual) thicknesses, then we can build more robust networks. Also, this pre-training strategy would be a better form of initialization as compared to standard initialization strategies such as using ImageNet weights. Not only does pretraining with estimates from physics simulations helps in improving generalizability, but can also make the black box neural networks more reliable for scientific data processing such as ice layer tracking.

<!-- end of reading notes -->

## Citation

```text
Debvrat Varshney, Oluwanisola Ibikunle, John Paden, Maryam Rahnemoonfar (2022). Learning Snow Layer Thickness Through Physics Defined Labels. IGARSS 2022 - 2022 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss46834.2022.9884370
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
