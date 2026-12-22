[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Super-resolution

# An Unsupervised Deep Learning Method for the Super-Resolution of Radar Sounder Data

**Elena Donini, Amar Kasibovic, Miguel Hoyo Garcia, Lorenzo Bruzzone, Francesca Bovolo**

*IGARSS 2022 - 2022 IEEE International Geoscience and Remote Sensing Symposium* · 2022 · Further reading · 10.1109/igarss46834.2022.9884343

[Publisher](https://doi.org/10.1109/igarss46834.2022.9884343)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-17)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar sounders (RSs) are widely used to image profiles (radargrams) of the subsurface of planetary bodies and the Earth. However, despite the huge scientific return from radargram analyses, their horizontal and vertical resolutions are limited by technical factors. Even if methods exist for improving the resolution, these are still limited by technical factors and introduce artifacts. This paper proposes an unsupervised deep-learning method that synthesizes accurate super-resolved radargrams overcoming these limitations. The method adopts the Cycle-Consistent Adversarial Network (CyleGAN) that learns the mapping function between the lowand high-resolution data distributions. The network is adapted to match the lowand high-resolution radargram characteristics, including the differences in dimensions and radiometric properties. The proposed method was successfully validated on airborne data at higher resolution and simulated data with lower resolution.

## Conclusion

The paper proposed a deep-learning-based method for generating super-resolved radargrams in an unsupervised way. The method solves a strongly ill-posed problem by exploiting generative models trained to learn the geometric and radiometric properties of the radargrams and the mapping function between the lowand high-resolution domains. Such mapping function can be used to super-resolve previously unseen low-resolution radargrams. The method is applicable when the low and high resolution data are imaging similar geological targets. Considering this constraint, the method can be used for super-resolving any radar sounder data (e.g., future STRATUS [8] coupled with MCoRDS). The method showed promising results in validating low-resolution simulated EORS and high-resolution MCoRDS data. However, it must be further developed to constrain better the reconstruction avoiding artifacts and better model the signal statistics. Note that given that the super-resolution problem is strongly ill-posed, the architecture choice, the training set size, and the selection of the network parameters (e.g., kernel dimension and receptive field) are crucial because they define the constraints in the super-resolution process. As future work, we plan to investigate how to mitigate the low-pass effect and generate super-resolved patches with finer details. Moreover, we plan to use a larger multi-sensor training dataset that may help to reduce the size and number of artifacts.

<!-- end of reading notes -->

## Citation

```text
Elena Donini, Amar Kasibovic, Miguel Hoyo Garcia, Lorenzo Bruzzone, Francesca Bovolo (2022). An Unsupervised Deep Learning Method for the Super-Resolution of Radar Sounder Data. IGARSS 2022 - 2022 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss46834.2022.9884343
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
