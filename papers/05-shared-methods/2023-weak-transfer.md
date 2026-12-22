[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Transfer learning

# A Weakly Supervised Transfer Learning Approach for Radar Sounder Data Segmentation

**Miguel Hoyo García, Elena Donini, Francesca Bovolo**

*IEEE Transactions on Geoscience and Remote Sensing* · 2023 · Further reading · 10.1109/tgrs.2023.3252939

[Publisher](https://doi.org/10.1109/tgrs.2023.3252939)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-06)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Airborne radar sounders (RSs) are active sensors that acquire subsurface data for Earth observation. RS data (radargrams) provide information on buried geology by imaging subsurface dielectric discontinuities. Recently, several automatic RS target identification techniques have been proposed, with convolutional neural network (CNN)-based methods being the most promising. However, they require numerous labeled data that are hard to retrieve in the subsurface environment targeted by RS. Furthermore, they are not designed to effectively deal with problems showing unbalanced classes, such as RS segmentation. We introduce newer cryosphere subsurface targets in the inland and coastal areas that can have a very low probability. To deal with the higher complexity and variability than previous works, we propose a transfer learning framework for RS data to mitigate the need for a large amount of labeled data and handle extremely unbalanced target classes. Herewith, we propose two transfer learning-based mechanisms for radargram segmentation. The first uses a lightweight architecture whose pretraining is supervised with a large labeled dataset from other domains. The second mechanism uses a deep architecture pretrained in the RS domain, considering the pretest task of radargram reconstruction. The architectures are modified to deal with the characteristics of RS data and the radargram segmentation task. Finally, both methods are fine-tuned with a few labeled radargrams to learn radargram features useful for segmentation. We reveal experimental results on radargrams acquired in Antarctica by MCoRDS-1 and MCoRDS-3. The results demonstrate the effectiveness of transfer learning for radargram segmentation.

## Conclusion

We successfully proposed a novel framework for transfer learning for weakly supervised RS data segmentation. Within the framework, we propose two transfer learning approaches to address the lack of labeled data in the RS domain. The experimental results show that the proposed approaches can accurately identify the target classes and distinguish between classes in the inland and coastal area (novel in the literature) despite the strongly unbalanced priors.

The results proved the effectiveness of the transfer learning framework, which allowed the robust pretrain of a lightweight and a deep CNN to perform radargram segmentation accurately. The lightweight CNN strongly increases the performance from about 60% (random initialization) to more than 96% when pretrained with ImageNet. When pretraining with radar data, the deep CNN accuracy improves from 94% to more than 96%. However, Case II is more computationally expensive in terms of training time and hardware resources. Moreover, transfer learning effectiveness is evident when fine-tuning with a reduced amount of labeled samples (a hundred). The deeper CNN performs better than the lightweight CNN when fine-tuned with a larger dataset at a higher computational time cost. However, as the size of fine-tuning dataset decreases, the lightweight CNN performs better than the deeper CNN. Therefore, the lightweight CNN pretrained on ImageNet is extremely convenient when the computational resources are constrained or the labeled data availability is limited. On the other hand, the deeper CNN pretrained on radar data is more suitable for more accurate segmentation maps. Furthermore, data augmentation has a limited impact on large and medium datasets. However, on small and simple datasets, such as MCoRDS-1, the performance of training with data augmentation improves by about 5%. For a more complex dataset, such as MCoRDS-3, the accuracy when training with a minimal dataset with and without data augmentation is similar (about 80%). Remarkably, the performance using the same campaigns for training and testing is comparable (a few % lower) to using different campaigns for training and testing. This indicates that radargrams can be accurately segmented with the existing fine-tuned networks without requiring further training. In addition, the inferior results obtained by the unadapted CNN and without transfer learning prove the proposed techniques’ effectiveness in analyzing RS data with DL approaches.

In future works, we plan to test the proposed framework and methodologies to detect more subsurface targets, such as basal ice, and study how to adapt the networks to segment radargrams independently of their acquisition location (e.g., Antarctica and Greenland) or sensor (e.g., MCoRDS1 and MCoRDS-3). Moreover, we aim to use the proposed approaches to analyze planetary RS data of icy and arid areas.

<!-- end of reading notes -->

## Citation

```text
Miguel Hoyo García, Elena Donini, Francesca Bovolo (2023). A Weakly Supervised Transfer Learning Approach for Radar Sounder Data Segmentation. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2023.3252939
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
